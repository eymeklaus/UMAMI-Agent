import os
from dotenv import load_dotenv
import yaml
from pyprojroot import here
import shutil

print("Environment variables are loaded:", load_dotenv()) # load_dotenv() reads a file named .env and loads its variables into the Python enviorment

class LoadConfig:  # creating a class that store all project configuration
    def __init__(self) -> None:  # executes the function
        with open(here("configs/app_config.yml")) as cfg: #opening configuration file, use pyprojroot, this one replace the path of the configs
            app_config = yaml.load(cfg, Loader=yaml.FullLoader) # this reads the directories save in the !app_config.yml

        self.load_directories(app_config)

    def load_directories(self, app_config): # this function reads the directories and replace the internally the actual paths
        self.stored_csv_xlsx_directory = here(
            app_config["directories"]["stored_csv_xlsx_directory"] # later assign the place where it should be stored
        )
        self.sqldb_directory = str(
            here(app_config["directories"]["sqldb_directory"])
        )
        self.uploaded_files_sqldb_directory = str(
            here(app_config["directories"]["uploaded_files_sqldb_directory"])
        )
        self.stored_csv_xlsx_sqldb_directory = str(
            here(app_config["directories"]["stored_csv_xlsx_sqldb_directory"])
        )

    def remove_directory(self, directory_path: str):# this function can delete and remove the entire directory and all its  content, useful to rebuild a database from scratch
        if os.path.exists(directory_path):
            shutil.rmtree(directory_path)
