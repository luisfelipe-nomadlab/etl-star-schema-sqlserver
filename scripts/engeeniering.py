import pandas as pd
import logging

logger = logging.getLogger(__name__)

def data_engineering(dataframes_dict: dict):
    try:
        patients = dataframes_dict.get('patients')
        services = dataframes_dict.get('services_weekly') 
        schedule = dataframes_dict.get('staff_schedule')   
        staff = dataframes_dict.get('staff')
    except Exception as e:
        logger.error(f"Erro ao desempacotar DataFrames do dicionário: {e}")
        return None, None, None, None
    
    df_patients = patients.copy()
    df_services = services.copy()
    df_schedule = schedule.copy()
    df_staff = staff.copy()
    
    df_patients["arrival_date"] = pd.to_datetime(df_patients["arrival_date"])
    df_patients["departure_date"] = pd.to_datetime(df_patients["departure_date"])
    
    df_patients["stay"] = (df_patients["departure_date"] - df_patients["arrival_date"]).dt.days
    df_patients["nps"] = pd.cut(df_patients["satisfaction"],
                                 bins=[0, 60, 80, 100],
                                 labels=["baixo", "medio", "alto"],
                                 include_lowest=True)
    df_patients["age_group"] = pd.cut(df_patients["age"],
                                       bins=[0, 12, 18, 35, 100],
                                       labels=["crianca", "adolescente", "adulto", "idoso"],
                                       include_lowest=True)
    
    epsilon = 1e-6
    df_services["tax_admission"] = (df_services["patients_admitted"] / (df_services["patients_request"] + epsilon)) * 100
    df_services["tax_refusal_rate"] = (df_services["patients_refused"] / (df_services["patients_request"] + epsilon)) * 100
    df_services["tax_bed_utilization"] = (df_services["patients_admitted"] / (df_services["available_beds"] + epsilon)) * 100

    df_services['capacity_gap'] = df_services['patients_request'] - df_services['available_beds']
    df_services['occupancy_rate'] = (df_services['patients_admitted'] / df_services['available_beds']).clip(0, 1)
    df_services['efficiency_ratio'] = df_services['patients_admitted'] / df_services['patients_request']

    df_services['utilization_tier'] = pd.cut(df_services['tax_bed_utilization'],
                                             bins=[0, 60, 85, 100, 200],
                                             labels=['subutilizado', 'ideal', 'alto', 'acima da capacidade'],
                                             include_lowest=True)
    
    logger.info(f"df_patients: {len([col for col in df_patients.columns if col not in patients.columns])} novas variáveis criadas.")
    logger.info(f"df_services: {len([col for col in df_services.columns if col not in services.columns])} novas variáveis criadas.")
    
    return df_patients, df_services, df_staff, df_schedule