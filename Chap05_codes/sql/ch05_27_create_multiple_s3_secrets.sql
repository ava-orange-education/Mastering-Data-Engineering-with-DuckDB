INSTALL httpfs; 
LOAD httpfs;
CREATE SECRET secret1 (
    TYPE s3,
    KEY_ID 'key1',
    SECRET 'value1',
    SCOPE 's3://bucket-one'
);

CREATE SECRET secret2 (
    TYPE s3,
    PROVIDER credential_chain,
    PROFILE 'default',
    REGION 'us-west-2',
    SCOPE 's3://bucket-two'
);
