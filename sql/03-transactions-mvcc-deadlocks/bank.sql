CREATE TABLE accounts (
  name  TEXT PRIMARY KEY,
  money INTEGER CHECK (money >= 0)
);

INSERT INTO accounts VALUES ('Ann', 100), ('Ben', 50);
