Automation Script

    # Automatically delete screenshots taken every morning

    # Screenshot file type example: Screenshot 2026-10-21 at 5.23.14 PM.png

Rules for script to decide that file is a screenshot

    Must start with string 'Screenshot'

    Must have valid date sequence after screenshot in a year month day order separated by dashes > decided against as the other rules provide enough robustness, this would be over-engineering and better left to future project for now.

    Must have string 'at' after valid data sequence

    Must end with 'PM' or 'AM'

    Must be a png file

