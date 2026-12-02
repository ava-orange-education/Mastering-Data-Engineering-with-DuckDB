DROP SECRET __default_openai;
CREATE SECRET (
    TYPE OPENAI,
    API_KEY 'your-new-api-key');
