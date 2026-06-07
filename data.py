import pandas as pd
import threading

class BaseLoader:
    def load(self, path: str) -> pd.DataFrame:
        raise NotImplementedError("Bu metot alt siniflar tarafindan doldurulmalidir!")

class CSVLoader(BaseLoader):
    def load(self, path: str) -> pd.DataFrame:
        print(f"[LOG] CSV dosyasi yukleniyor: {path}")
        return pd.read_csv(path)

class JSONLoader(BaseLoader):
    def load(self, path: str) -> pd.DataFrame:
        print(f"[LOG] JSON dosyasi yukleniyor: {path}")
        return pd.read_json(path)

class DataLoaderFactory:
    @staticmethod
    def get_loader(file_type: str) -> BaseLoader:
        if file_type.lower() == 'csv':
            return CSVLoader()
        elif file_type.lower() == 'json':
            return JSONLoader()
        else:
            raise ValueError(f"Desteklenmeyen dosya tipi: {file_type}")

def parallel_load_datasets(file_paths: dict) -> dict:
    loaded_data = {}
    threads = []

    def worker(name, path, f_type):
        loader = DataLoaderFactory.get_loader(f_type)
        loaded_data[name] = loader.load(path)

    for name, info in file_paths.items():
        t = threading.Thread(target=worker, args=(name, info["path"], info["type"]))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
        
    return loaded_data