# populate_initial_data.py
from diagnosis.models import Symptom, Disease

symptoms = [
    ("gatal_malam","Gatal hebat terutama malam hari"),
    ("ruam","Ruam merah di kulit"),
    ("bintik_merah","Bintik kecil berair/nanah"),
    ("garis_tipis","Garis tipis di kulit (jalur tungau)"),
    ("kulit_bersisik","Kulit bersisik / mengelupas"),
    ("infeksi_garukan","Infeksi sekunder akibat garukan"),
    ("lokasi_sela_jari","Gatal di sela jari / pergelangan / lipatan"),
    ("penularan_keluarga","Gatal menyerang beberapa anggota keluarga")
]

for code, name in symptoms:
    Symptom.objects.update_or_create(code=code, defaults={"name":name})

Disease.objects.update_or_create(name="Skabies")
Disease.objects.update_or_create(name="Bukan Skabies")

print("✅ Symptom & Disease dibuat/diupdate.")
