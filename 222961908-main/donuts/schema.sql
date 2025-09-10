CREATE TABLE IF NOT EXISTS "ingredients"(
    "id"      INT,
    "type"    TEXT,
    "price"   TEXT,
    PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS "donuts"(
    "id"      INT,
    "name"    TEXT,
    "glutten_fee" TEXT,
    "price"    TEXT,
    PRIMARY KEY ("id")
);

CREATE TABLE IF NOT EXISTS "customers"(
    "id"         INT,
    "first_name" TEXT,
    "last_name"  TEXT,
    PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "orders"(
    "id"            INT,
    "donut_id"      INT,
    "customer_id"   INT,
    PRIMARY KEY("id"),
    FOREIGN KEY("donut_id")     REFERENCES "donuts""id",
    FOREIGN KEY("customer_id")  REFERENCES "customers""id"

);
