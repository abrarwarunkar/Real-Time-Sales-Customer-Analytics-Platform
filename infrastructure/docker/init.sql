-- Create schemas for separation of concerns
CREATE SCHEMA IF NOT EXISTS transactional;
CREATE SCHEMA IF NOT EXISTS analytics;

-- You could also split into separate databases if preferred, but schemas work well for this scale.
