-- FIKALYNDIA ERP | 2026-12-29
-- PostgreSQL 54000: covering B-tree included unbounded jsonb doc.
-- Preserves exact lookup keys, predicate and canonical name; no customer DML.
-- Execute during controlled maintenance, after stopping import writers.
BEGIN;
SET LOCAL lock_timeout = '5s';
SET LOCAL statement_timeout = '90s';

DO $repair$
DECLARE
  old_name constant text := 'entity_indexes_customer_company_profile_doc_idx';
  tmp_name constant text := 'entity_indexes_customer_company_profile_keys_20261229_idx';
  previous_ddl constant text := 'CREATE INDEX entity_indexes_customer_company_profile_doc_idx ON public.entity_indexes USING btree (entity_id, organization_id, tenant_id) INCLUDE (doc) WHERE ((deleted_at IS NULL) AND (entity_type = ''customers:customer_company_profile''::text) AND (organization_id IS NOT NULL) AND (tenant_id IS NOT NULL))';
  expected_ddl constant text := replace(previous_ddl, ' INCLUDE (doc)', '');
  r record;
  candidate record;
BEGIN
  SELECT pg_get_indexdef(i.oid) AS ddl, ix.indisunique, ix.indisprimary,
         ix.indisvalid, ix.indisready,
         (SELECT count(*) FROM pg_constraint WHERE conindid = i.oid) AS constraints
    INTO r
    FROM pg_index ix JOIN pg_class i ON i.oid = ix.indexrelid
    JOIN pg_namespace n ON n.oid = i.relnamespace
   WHERE n.nspname = 'public' AND i.relname = old_name;
  IF NOT FOUND OR r.indisunique OR r.indisprimary OR NOT r.indisvalid
     OR NOT r.indisready OR r.constraints <> 0 THEN
    RAISE EXCEPTION 'Unexpected or unsafe existing index';
  END IF;
  IF r.ddl = expected_ddl THEN
    RETURN;
  END IF;
  IF r.ddl <> previous_ddl OR to_regclass('public.' || tmp_name) IS NOT NULL THEN
    RAISE EXCEPTION 'Exact index precondition failed';
  END IF;

  EXECUTE format('CREATE INDEX %I ON public.entity_indexes USING btree (entity_id, organization_id, tenant_id) WHERE deleted_at IS NULL AND entity_type = ''customers:customer_company_profile'' AND organization_id IS NOT NULL AND tenant_id IS NOT NULL', tmp_name);
  SELECT pg_get_indexdef(i.oid) AS ddl, ix.indisvalid, ix.indisready
    INTO candidate
    FROM pg_index ix JOIN pg_class i ON i.oid = ix.indexrelid
    JOIN pg_namespace n ON n.oid = i.relnamespace
   WHERE n.nspname = 'public' AND i.relname = tmp_name;
  IF NOT FOUND OR NOT candidate.indisvalid OR NOT candidate.indisready
     OR replace(candidate.ddl, tmp_name, old_name) <> expected_ddl THEN
    RAISE EXCEPTION 'Replacement index verification failed';
  END IF;
  EXECUTE format('DROP INDEX public.%I', old_name);
  EXECUTE format('ALTER INDEX public.%I RENAME TO %I', tmp_name, old_name);
  IF pg_get_indexdef(to_regclass('public.' || old_name)) IS DISTINCT FROM expected_ddl THEN
    RAISE EXCEPTION 'Postcondition failed';
  END IF;
END
$repair$;
COMMIT;

-- Rebuild the affected native query-index profile through the scoped ERP CLI,
-- then require nine contact/geography fields and compound category filters
-- to match the private source before restarting batch import.
-- Upstream ORM metadata still declares INCLUDE(doc); align that declaration
-- and future migration snapshots in the fork before deploying schema changes.
