
  create view "airflow"."public"."transformation__dbt_tmp"
    
    
  as (
    SELECT * FROM "airflow"."public"."raw_data"
  );