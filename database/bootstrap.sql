\set ON_ERROR_STOP on

SELECT NOT EXISTS (
    SELECT 1 FROM pg_roles
    WHERE rolname = 'algo_app'
) AS create_user \gset

\if :create_user
    CREATE ROLE algo_app LOGIN
        NOSUPERUSER NOCREATEDB NOCREATEROLE;
    \password algo_app
\endif

SELECT 'CREATE DATABASE algo_trading OWNER algo_app'
WHERE NOT EXISTS (
    SELECT 1 FROM pg_database
    WHERE datname = 'algo_trading'
) \gexec