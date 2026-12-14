# Test Log

Automated checks run with:
`python -m unittest discover -s tests -v`

Result in the project-generation environment: **PASS** (11 tests).

Covered cases:
1. Valid CSV row.
2. Empty CSV.
3. Missing required column.
4. Invalid date.
5. Non-numeric temperature.
6. Missing numeric value.
7. Humidity above 100%.
8. Negative rainfall.
9. Extreme rainfall value (300 mm) is accepted as a numeric reading for flagging/review.
10. Heavy-rain threshold is strictly greater than 64.5 mm.
11. Heat threshold is strictly greater than 40 °C.

Test output:
```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_empty_file (test_data_validation.TestWeatherCSVValidation.test_empty_file) ... ok
test_extreme_rain_is_valid_input (test_data_validation.TestWeatherCSVValidation.test_extreme_rain_is_valid_input) ... ok
test_heat_threshold (test_data_validation.TestWeatherCSVValidation.test_heat_threshold) ... ok
test_heavy_rain_threshold (test_data_validation.TestWeatherCSVValidation.test_heavy_rain_threshold) ... ok
test_humidity_above_100 (test_data_validation.TestWeatherCSVValidation.test_humidity_above_100) ... ok
test_invalid_date (test_data_validation.TestWeatherCSVValidation.test_invalid_date) ... ok
test_missing_column (test_data_validation.TestWeatherCSVValidation.test_missing_column) ... ok
test_missing_numeric (test_data_validation.TestWeatherCSVValidation.test_missing_numeric) ... ok
test_negative_rain (test_data_validation.TestWeatherCSVValidation.test_negative_rain) ... ok
test_non_numeric_temperature (test_data_validation.TestWeatherCSVValidation.test_non_numeric_temperature) ... ok
test_valid_row (test_data_validation.TestWeatherCSVValidation.test_valid_row) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.031s

OK
```

Note: These are automated input-validation and threshold tests. A live Groq API call and Streamlit Community Cloud deployment have not been tested; verify them using your own API key before submission.
