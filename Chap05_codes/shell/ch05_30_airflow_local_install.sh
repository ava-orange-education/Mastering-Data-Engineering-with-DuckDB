# create a directory (sudo, if needed for permissions -- prefer creating in our home dir)
mkdir -p ~/airflow
cd ~/airflow

# create and activate Python venv
python3 -m venv airflow_env
source airflow_env/bin/activate

# Upgrade pip and packaging tools
pip install --upgrade pip setuptools wheel
pip install flask_appbuilder

# install airflow
# For a reproducible install, pin the version and use the matching constraints
# file instead. Airflow is both a library and an application, so an
# unconstrained install can resolve to a broken dependency set. Substitute your
# Airflow and Python versions in the URL:
# pip install "apache-airflow==3.0.3" \
#   --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.0.3/constraints-3.9.txt"
pip install apache-airflow 

# Install providers fab, to make the FAB auth manager classes and helpers available
pip install  apache-airflow-providers-fab

# Setup environment variable
export AIRFLOW_HOME=$(pwd)
# (Optional) Based on use-case update airflow config file, follow this for basic dev setup 
executor = LocalExecutor
auth_manager= airflow.providers.fab.auth_manager.fab_auth_manager.FabAuthManager
# now run the below command for airflow standalone
airflow standalone 
