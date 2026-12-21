-- 3. Which spare devices can be issued?
SELECT device_id, device_type, assigned_to AS location
FROM devices
WHERE status = 'Spare';
