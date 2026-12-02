-- macros/generate_surrogate_key.sql
{% macro generate_surrogate_key(columns) %}
lower(md5({{ columns | join(" || '|' || ") }}))
{% endmacro %}
