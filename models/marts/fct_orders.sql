-- models/marts/fct_orders.sql
select * from {{ ref('stg_orders') }}
