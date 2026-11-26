CREATE TABLE IF NOT EXISTS games (
                                   id INT PRIMARY KEY AUTO_INCREMENT,
                                   secret_code INT,
                                   attempts_used INT SET DEFAULT 0,
                                   status CHAR SET DEFAULT in_progress,
                                    )



