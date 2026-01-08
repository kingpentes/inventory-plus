-- Membuat database
CREATE DATABASE IF NOT EXISTS gudang;
USE gudang;

-- Tabel USER untuk login/register
CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabel databarang untuk inventory
CREATE TABLE IF NOT EXISTS databarang (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nomor_barang VARCHAR(20) NOT NULL UNIQUE,
    NamaBarang VARCHAR(255) NOT NULL,
    Jumlah INT NOT NULL DEFAULT 0,
    HargaBeli DECIMAL(15, 2) NOT NULL DEFAULT 0,
    HargaJual DECIMAL(15, 2) NOT NULL DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
