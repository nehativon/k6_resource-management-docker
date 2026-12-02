
# Kelompok 6 Resource Management Docker

Proyek pengujian Resource Management pada Docker Container menggunakan workload Python.

## Struktur Berkas

- workload.py : program pengujian bilangan prima
- Dockerfile : konfigurasi image Docker

## Build Image

```bash
docker build -t uji-resource .
```

## Menjalankan Baseline

```bash
docker run --rm uji-resource
```

## Menjalankan Pengujian CPU

```bash
docker run --cpus="0.5" --rm uji-resource
docker run --cpus="1" --rm uji-resource
docker run --cpus="2" --rm uji-resource
```

## Menjalankan Pengujian Memori

```bash
docker run --memory="256m" --rm uji-resource
docker run --memory="512m" --rm uji-resource
docker run --memory="1g" --rm uji-resource
```
