from __future__ import annotations

from pathlib import Path

from src.scripts.extract_files import ExtractFiles
from src.config.settings import Settings


class Main:
	def __init__(self) -> None:
		self.settings = Settings()
		self.settings.validar_credenciales()
		self.aws_access_key_id = self.settings.AWS_ACCESS_KEY_ID
		self.aws_secret_access_key = self.settings.AWS_SECRET_ACCESS_KEY

	def run(self) -> None:
		extractor = ExtractFiles()
		downloaded_files = extractor.extract_csv_files(
			aws_access_key_id=self.aws_access_key_id,
			aws_secret_access_key=self.aws_secret_access_key,
			bucket_name=self.settings.BUCKET_NAME,
			region_name=self.settings.REGION_NAME,
		)

		print("\nCSV descargados en data/:")
		if not downloaded_files:
			print("- No se descargaron archivos CSV.")
			return

		for file_path in downloaded_files:
			print(f"- {Path(file_path)}")


if __name__ == "__main__":
	Main().run()
