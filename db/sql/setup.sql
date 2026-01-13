CREATE DATABASE IF NOT EXISTS teste_qd;
USE teste_qd;

CREATE TABLE IF NOT EXISTS usuario (
    usuario_id INT  PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    status ENUM('ATIVO', 'INATIVO', 'BLOQUEADO'),
    created_At DATE -- Sem default, pois vem do CSV
);

CREATE TABLE IF NOT EXISTS municipio (
    municipio_id INT  PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    created_At DATE
);

CREATE TABLE IF NOT EXISTS place (
    place_id INT  PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    municipio_id INT NOT NULL,
    status ENUM('ATIVO', 'INATIVO', 'BLOQUEADO'),
    created_At DATE,
    FOREIGN KEY (municipio_id) REFERENCES municipio(municipio_id)
);

CREATE TABLE IF NOT EXISTS pedido (
    pedido_id INT  PRIMARY KEY,
    usuario_id INT NOT NULL,
    place_id INT NOT NULL,
    created_At DATE,
    status ENUM('ENTREGUE', 'NAO ENTREGUE'),
    FOREIGN KEY (usuario_id) REFERENCES usuario(usuario_id),
    FOREIGN KEY (place_id) REFERENCES place(place_id)
);