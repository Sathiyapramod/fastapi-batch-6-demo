*Validation Rules for Each Field:*
1. `id` (whole number) -> Required. Must be *greater than 0*.
2. `job_title` (text) -> Required. Must be between *4 and 50 characters* long.
3. `location` (text) -> Optional (defaults to `"Chennai"` if omitted). If provided, must be between *2 and 30 characters* long.
4. `salary` (decimal/number) -> Required. Must be *greater than 0* and *less than or equal to 100* (in LPA).