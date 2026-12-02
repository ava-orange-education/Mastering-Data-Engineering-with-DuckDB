CREATE SECRET iceberg_secret (
    TYPE ICEBERG,
    CLIENT_ID '<your-client-id>',
    CLIENT_SECRET '<your-client-secret>',
    OAUTH2_SERVER_URI 'https://catalog.example.com/v1/oauth/tokens'
);
