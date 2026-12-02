CREATE OR REPLACE SECRET (
    TYPE s3,
    PROVIDER credential_chain,
    CHAIN 'env;config'
);
