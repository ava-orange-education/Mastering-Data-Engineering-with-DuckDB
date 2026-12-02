-- Adding symmetric keys with valid lengths but different example values
PRAGMA add_parquet_key('key128', 'A1B2C3D4E5F60718');           -- 128-bit key (16 bytes)
PRAGMA add_parquet_key('key192', 'A1B2C3D4E5F60718A9B0C1D2');   -- 192-bit key (24 bytes)
PRAGMA add_parquet_key('key256', 'A1B2C3D4E5F60718A9B0C1D2E3F40516'); -- 256-bit key (32 bytes)

-- Alternatively, use base64 encoding for the 256-bit key
PRAGMA add_parquet_key('key256base64', 'QTFCMkMzRDRFNUY2MDcxOEE5QjBDMUQyRTNGNDA1MTY=');
