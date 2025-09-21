# Titanic Survival Analyzer

Hey! This is my project where I mess around with Titanic data to see who survived and who didn’t. I am a second year student studying Information Technology and I built this to practice my Python and data analysis skills.

## What does it do?

- Loads Titanic passenger data (in a fancy Parquet file)
- Cleans up missing stuff (like ages and where people got on the boat)
- Uses SQL (DuckDB) to find out survival rates by class and gender
- Makes a chart so you can see who had the best chance!

## How to run it

1. Make sure you have Python installed.
2. Install the stuff you need:
    ``` pip install -r requirements.txt
    ```
3. Put the `titanic.parquet` in the correct folder and fix the code to you likeness
4. Run the code:
    ```
    python TitanicFile.py
    ```

## What you need

Check `requirements.txt` for all the Python libraries.

## Notes

- I added the actuall file into Data folder, its from TabLab Sample data.
- If you have any tips or see mistakes, let me know! I’m still learning.

Thanks for checking out my project!