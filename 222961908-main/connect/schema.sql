CREATE TABLE "users"(
    "id" INT,
    "first_name" TEXT NOT NULL,
    "last_name" TEXT NOT NULL,
    "password" TEXT,
    PRIMARY KEY("id")
);
-- ========================
-- school table
-- ========================
CREATE TABLE IF NOT EXISTS "schools"(
    "id" INT ,
    "name" TEXT NOT NULL,
    "type" TEXT,
    "location" TEXT,
    "founded_year" INT ,
    PRIMARY KEY("id")
);
-- ========================
-- Campagnie's table
-- ========================

CREATE TABLE IF NOT EXISTS "compagnies"(
    "id" INT ,
    "name" TEXT NOT NULL,
    "type_industry" TEXT,
    "location" TEXT,
    PRIMARY KEY("id")
);


-- ========================
-- Connections with People
-- ========================

CREATE TABLE UserConnections (
    "user_id_1"      INT,
    "user_id_2"      INT,
    "connected_date" TEXT DEFAULT CURRENT_DATE,
    PRIMARY KEY ("user_id_1", "user_id_2"),
    FOREIGN KEY ("user_id_1") REFERENCES "users""id",
    FOREIGN KEY ("user_id_2") REFERENCES "Users""id",
    CHECK ("user_id_1" <> "user_id_2")
);

-- ========================
-- Connections with Schools
-- ========================

CREATE TABLE UserSchools (
    "user_id"        INT ,
    "school_id"      INT ,
    "start_date"     TEXT NOT NULL,
    "end_date"       TEXT,
    "degree"         TEXT,
    FOREIGN KEY ("user_id") REFERENCES "users""id",
    FOREIGN KEY ("school_id") REFERENCES "schools""id"
);

-- ========================
-- Connections with Companies
-- ========================

CREATE TABLE UserCompanies (
    "user_id"         INT NOT NULL,
    "company_id"      INT NOT NULL,
    "start_date"      TEXT NOT NULL,
    "end_date"        TEXT,
    "title"           TEXT,
    FOREIGN KEY ("user_id") REFERENCES "users""id",
    FOREIGN KEY ("company_id") REFERENCES "companies""id"
);
