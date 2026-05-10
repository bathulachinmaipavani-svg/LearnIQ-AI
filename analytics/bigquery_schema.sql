-- BigQuery Schema for LearnIQ AI Analytics

-- Table: user_activity
CREATE TABLE `learniq-ai.analytics.user_activity` (
  user_id STRING,
  timestamp TIMESTAMP,
  subject STRING,
  topic STRING,
  duration_minutes INT64,
  education_level STRING,
  interaction_type STRING -- 'chat', 'quiz', 'study_plan'
);

-- Table: performance_metrics
CREATE TABLE `learniq-ai.analytics.performance_metrics` (
  user_id STRING,
  date DATE,
  readiness_score FLOAT64,
  weak_topics ARRAY<STRING>,
  strong_topics ARRAY<STRING>,
  total_study_time_hrs FLOAT64
);

-- Looker Studio Integration Guide:
-- 1. Connect BigQuery to Looker Studio.
-- 2. Select 'performance_metrics' table.
-- 3. Create a 'Time Series' chart for total_study_time_hrs.
-- 4. Create a 'Scorecard' for readiness_score.
-- 5. Create a 'Bar Chart' for weak_topics frequency.
