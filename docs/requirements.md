# Requirements

<!-- markdownlint-disable MD013 --><!-- Tables cannot be split up over lines, hence will break 80 characters per line -->

Requirement ID|Requirement description                                    |Acceptance criteria   |Test cases
--------------|-----------------------------------------------------------|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------
R1            |Reading the data file follows best practices               |Passes all test cases |The data file `data/uppsala_tm_1722-2022.dat` is parsed correctly by a function called `read_data`
R1.1          |The data file can be read                                  |Passes the test case  |The content of the file can be read without errors
R1.2          |Reading the data file produces a table                     |Passes the test case  |Reading the data file produces a table with 6 columns
R1.3          |The table has the correct column names                     |Passes the test case  |The column names are `year`, `month`, `day`, `temperature`, `corrected_temperature` and `data_id`, matching the description in `data/uppsala_tm_1722-2022.txt`
R1.4          |The table has the correct content                          |Passes the test case  |The first row of the table matches exactly the first line of the file, i.e. `1722`, `1`, `12`, `1.9`, `1.8` and `1`
.             |.                                                          |Passes the test case  |The table has as many rows as the file has lines, i.e. `109927`
R1.5          |The data file is read in a short time                      |Passes the test case  |The file is read within 1 second
R1.6          |Reading an absent file gives an error                      |Passes the test case  |If the file cannot be found, create a helpful error message, that includes the path of the absent file
R1.7          |Table column names are documented                          |Passes the test case  |The documentation contains the names of the columns
.             |.                                                          |Two humans agree      |The documentation describes the content of the columns
R2            |Can work with date strings                                 |Passes all test cases |.
R2.1          |The function `is_date` detects a date correctly            |Passes all test cases |`is_date` returns true if the string passed to it is `1722-01-12`
R2.1.1        |`is_date` works on a string                                |Passes all test cases |`is_date` raises an exception if it is passed something else than a string as its only argument
R2.1.2        |`is_date` works on a string of the correct length          |Passes all test cases |`is_date` returns false if the string passed to it has a length other than 10, e.g. `nonsense`
R2.1.3        |A date string has a valid year                             |Passes all test cases |`is_date` returns false if the first 4 characters of a date string are not numbers, e.g. `XXXX-01-12`
R2.1.4        |A date string has a dash between year and month            |Passes all test cases |`is_date` returns false if the 5th character of a date string is not a dash, e.g. `1722X01-12`
R2.1.5        |A date string has a valid month                            |Passes all test cases |`is_date` returns false if the 6th and 7th character of a date string is not a number from `01` to and including `12`, e.g. `1722-99-12`
R2.1.6        |A date string has a dash between month and day             |Passes all test cases |`is_date` returns false if the 8th character of a date string is not a dash, e.g. `1722-01X12`
R2.1.7        |A date string has a valid day                              |Passes all test cases |`is_date` returns false if the 9th and 10th character of a date string is not a number from `01` to and including `31`, e.g. `1722-01-99`
R2.1.8        |Different months have different amounts of days            |Passes all test cases |`is_date` returns false if the date is not valid in regular years, e.g. `2022-02-31`
R2.1.9        |Leap years have 29 days in February                        |Passes all test cases |`is_date` returns true for the date 29th February of a leap year, e.g. `2020-02-29`, but false for a non-leap year, e.g. `2022-02-29`
R2.2          |The function `is_date` describes the date limits           |Two humans agree      |The documentation describes the limits of a date string, e.g. going from year 1 to and including year 9999
R3            |Can get the temperature of a date                          |Passes all test cases |.
R3.1          |The function `get_temperature`'s first argument is the data|Passes the test case  |Passing `get_temperature` the data read from the file as a first argument gives no exception
.             |.                                                          |Passes the test case  |Passing `get_temperature` any other type of data as a first argument raises an exception
R3.2          |The function `get_temperature`'s second argument is a date |Passes the test case  |Passing `get_temperature` a date string as a second argument gives no exception
.             |.                                                          |Passes the test case  |Passing `get_temperature` any other type of data as a second argument raises an exception
R3.3          |Getting a temperature outside of the measurements fails    |Passes the test case  |`get_temperature` raises an exception for a date before the first measurement, e.g. `1722-01-11`
.             |.                                                          |Passes the test case  |`get_temperature` raises an exception for a date after the last measurement, e.g. `2023-01-01`
R3.4          |Getting a temperature gives the measured temperature       |Passes the test case  |`get_temperature` returns `1.9` for the date `1722-01-12`
R4            |The analysis can be run as a script                        |Passes the test case  |After installing the dependencies in `requirements.txt`, running `python src/main.py` from the project root gives no error
R90           |Can convert temperature from Celsius to Kelvin             |Passes all test cases |`convert_celsius_to_kelvin(-273.15)` returns zero (Kelvin), `convert_celsius_to_kelvin(0)` returns `273.15` (Kelvin)
R91           |Can convert temperature from Kelvin to Celsius             |Passes all test cases |`convert_kelvin_to_celsius(0)` returns -273.15 (Celsius), `convert_kelvin_to_celsius(273.15)` returns `0` (Celsius)
R100          |Best practices are followed                                |All team members agree|We think we follow the best practices as found in the academic literature
R100.1        |Best practices are discussed                               |All team members agree|If the team agrees a practice found in the academic literature to be best, it is discussed
R100.2        |Decisions are made democratically                          |All team members agree|If there are candidate better practices, these are voted for/against
R100.3        |Decisions are adopted                                      |All team members agree|If a majority vote favors a practice, we adopt it

<!-- markdownlint-enable MD013 -->
