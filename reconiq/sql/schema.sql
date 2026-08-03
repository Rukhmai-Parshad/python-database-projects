CREATE DATABASE IF NOT EXISTS reconiq_db;

USE reconiq_db;
-- =====================================================
-- TABLE: sources
-- =====================================================

CREATE TABLE sources (
    source_id INT PRIMARY KEY AUTO_INCREMENT,
    source_name VARCHAR(255) NOT NULL,
    source_type ENUM('CSV', 'EXCEL') NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    total_records INT DEFAULT 0,
    import_status ENUM('IMPORTED', 'FAILED') DEFAULT 'IMPORTED',
    imported_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- TABLE: records
-- =====================================================

CREATE TABLE records (
    record_id BIGINT PRIMARY KEY AUTO_INCREMENT,
    source_id INT NOT NULL,
    record_key VARCHAR(100) NOT NULL,
    record_data JSON NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT uq_source_record UNIQUE (source_id, record_key),

    FOREIGN KEY (source_id)
        REFERENCES sources(source_id)
        ON DELETE CASCADE
);

-- =====================================================
-- TABLE: reconciliation_jobs
-- =====================================================

CREATE TABLE reconciliation_jobs (
    job_id INT PRIMARY KEY AUTO_INCREMENT,

    source_a INT NOT NULL,
    source_b INT NOT NULL,

    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    completed_at DATETIME NULL,

    total_matches INT DEFAULT 0,
    total_mismatches INT DEFAULT 0,
    total_missing_in_source_a INT DEFAULT 0,
    total_missing_in_source_b INT DEFAULT 0,

    duration_seconds INT DEFAULT NULL,

    status ENUM(
        'RUNNING',
        'COMPLETED',
        'FAILED'
    ) DEFAULT 'RUNNING',

    FOREIGN KEY (source_a)
        REFERENCES sources(source_id),

    FOREIGN KEY (source_b)
        REFERENCES sources(source_id)
);

-- =====================================================
-- TABLE: comparison_results
-- =====================================================

CREATE TABLE comparison_results (
    result_id BIGINT PRIMARY KEY AUTO_INCREMENT,

    job_id INT NOT NULL,

    record_key VARCHAR(100) NOT NULL,

    status ENUM(
        'MATCH',
        'MISMATCH',
        'MISSING_IN_A',
        'MISSING_IN_B'
    ) NOT NULL,

    matched_fields INT DEFAULT 0,
    mismatched_fields INT DEFAULT 0,

    differences JSON,

    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (job_id)
        REFERENCES reconciliation_jobs(job_id)
        ON DELETE CASCADE
);

-- =====================================================
-- TABLE: audit_logs
-- =====================================================

CREATE TABLE audit_logs (
    log_id BIGINT PRIMARY KEY AUTO_INCREMENT,

    job_id INT,

    log_level ENUM(
        'INFO',
        'WARNING',
        'ERROR'
    ) NOT NULL,

    message TEXT NOT NULL,

    logged_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (job_id)
        REFERENCES reconciliation_jobs(job_id)
        ON DELETE SET NULL
);

-- =====================================================
-- TABLE: reports
-- =====================================================

CREATE TABLE reports (
    report_id INT PRIMARY KEY AUTO_INCREMENT,

    job_id INT NOT NULL,

    report_name VARCHAR(255) NOT NULL,

    report_type ENUM(
        'CSV',
        'EXCEL',
        'JSON'
    ) NOT NULL,

    report_path VARCHAR(500) NOT NULL,

    file_size BIGINT,

    generated_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (job_id)
        REFERENCES reconciliation_jobs(job_id)
        ON DELETE CASCADE
);

-- =====================================================
-- INDEXES
-- =====================================================

CREATE INDEX idx_records_record_key
ON records(record_key);

CREATE INDEX idx_jobs_status
ON reconciliation_jobs(status);

CREATE INDEX idx_results_status
ON comparison_results(status);