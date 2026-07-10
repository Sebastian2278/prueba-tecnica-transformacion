CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE acuerdos (
    id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    titulo         VARCHAR(150) NOT NULL,
    descripcion    TEXT,
    estado         VARCHAR(20) NOT NULL DEFAULT 'Pendiente'
                   CHECK (estado IN ('Pendiente', 'En Negociación', 'Cerrado')),
    fecha_creacion TIMESTAMP NOT NULL DEFAULT NOW(),
    creada_por     VARCHAR(50) NOT NULL
);

INSERT INTO acuerdos (titulo, descripcion, estado, creada_por) VALUES
('Renovación contrato proveedor', 'Ajuste de tarifas', 'Pendiente', 'admin'),
('Acuerdo cliente X', 'Reestructuración de cartera', 'En Negociación', 'admin');