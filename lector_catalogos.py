from pathlib import Path
import csv

path_disc = Path("F:/")
## Primero abriremos el archivo que estara en la raiz de cada disco duro llamado disk_id.txt donde se contendra su indice diferencial
with open(path_disc / "disk_id.txt" , "r", newline="", encoding="utf-8") as f_id:
    id = f_id.read()

## Luego abriremos o crearemos el .cvs crudo para extraer la data
with open("movie_data.csv", "w", newline="", encoding="utf-8") as f:
    ## Creamos una clase Path object que apunta al disco
    path_disc = Path("F:/")
    writer = csv.writer(f)
    writer.writerow(["movie name", "movie path", "movie size"])
    for movie in path_disc.rglob("*"):
        if movie.is_file() and movie.suffix == ".mkv":
            writer.writerow([movie.name, str(movie), movie.stat().st_size, id])


