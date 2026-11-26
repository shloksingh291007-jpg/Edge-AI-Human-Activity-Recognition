# Sensor CSV data format

The prediction input is a CSV with these columns:

| Column | Meaning |
|---|---|
| `timestamp` | Monotonic timestamp in seconds or milliseconds; retained for traceability |
| `acc_x`, `acc_y`, `acc_z` | Three accelerometer axes |
| `gyro_x`, `gyro_y`, `gyro_z` | Three gyroscope axes |

Rows must be ordered by timestamp. The current prediction implementation uses the six sensor channels
in row order; it does not currently resample irregular timestamps or align independently sampled sensor
streams. Ensure the data is synchronized and sampled consistently before inference.

## Important preprocessing compatibility

The UCI HAR loader reads the six `body_acc_*` and `body_gyro_*` signal files from the official dataset.
Those signals are not equivalent to arbitrary raw smartphone sensor values. A real phone collection should
record:
- device model and operating-system version;
- accelerometer and gyroscope units;
- whether gravity is included or removed;
- axis/orientation convention;
- requested and observed sampling rate;
- sensor synchronization method;
- filtering, resampling and normalization;
- phone placement and activity labels.

For a proper phone-specific experiment, prepare labelled windows from the phone data, use the same
preprocessing in training and inference, and evaluate on held-out sessions or participants. The current
UCI training script is a baseline demonstration; its model should not be treated as validated for an
unseen phone logger's raw stream.
