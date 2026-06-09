import pandas as pd
from pathlib import Path
import chardet

class CSVParser:

    def get_encoding(self, filename: str):
        csv_file_path = Path(filename)

        with csv_file_path.open("rb") as file_handle:
            detected_encoding = chardet.detect(file_handle.read())

            return detected_encoding

    def parse(self, filename: str):
        encoding = self.get_encoding(filename)

        transactions_dataframe = pd.read_csv(
            filename,
            sep=";",
            encoding=encoding["encoding"]
        )

        transactions = transactions_dataframe.to_dict(orient="records")

        #print(transactions[0]['Auftraggeber/Empf�nger'])
        return transactions
    
