CREATE OR REPLACE SECRET secret (
      TYPE s3,
      PROVIDER credential_chain,
      CHAIN 'env;config'
  );
