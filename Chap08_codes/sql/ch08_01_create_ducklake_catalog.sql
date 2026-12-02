-- Step 1: Install and load the DuckLake extension (You don't actually need LOAD ducklake because DuckDB can automatically load the extension when it is first used)
INSTALL ducklake; 
LOAD ducklake;

-- Step 2: Attach a local DuckLake catalog
ATTACH 'metadata.ducklake' AS lake (TYPE ducklake);

-- Step 3: Verify the catalog is active 
SHOW DATABASES;
