CREATE TABLE announcements (
    id BIGSERIAL PRIMARY KEY,
    title VARCHAR(120) NOT NULL,
    body TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO announcements (title, body) VALUES
    ('Перше оголошення', 'Тестовий запис номер один.'),
    ('Друге оголошення', 'Тестовий запис номер два.');
