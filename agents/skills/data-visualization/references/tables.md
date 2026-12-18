# Tables

Use these rules after Step 2 chooses a table. They apply to a table in HTML, Markdown, LaTeX, a spreadsheet, a slide, or a table library such as Great Tables, gt, or the pandas Styler. Where a rule here conflicts with SKILL.md, follow SKILL.md.

## Choose the kind of table

- Analytical table: it makes one point. Select only the rows and columns that support the point, and put the values to compare next to each other. Steps 3 to 5 of SKILL.md apply, including one emphasis.
- Reference table: readers look up values and copy them. Show complete data in a regular, predictable order, with no emphasis. In a report or a deck, put it in an appendix.
- One or two values: write them in a sentence, not in a table.

Keep the same structure, labels, and row order in all tables of a series. A change in the layout hides what is new in each table.

## Parts of a table

```
Table 1. <what> by <classification>, <where>: <when>      <- title
[In thousands. <qualification for the whole table>]       <- headnote
──────────────────────────────────────────────────────
                   │   <spanner heading>    │            <- spanner over related columns
<stub heading>     │ Total │ <col> │ <col>  │ <col>      <- column headings
──────────────────────────────────────────────────────
<group total>      │       │       │        │            <- stub (row labels) │ body (cells)
  <part>           │       │       │        │
  <part>           │       │       │        │
──────────────────────────────────────────────────────
¹ <footnote for one cell, row, or column>.                <- footnotes
Source: <citation>.                                       <- source note
```

The vertical bars only mark the parts. Do not draw them.

## Procedure

1. Put each variable on an axis. Put long lists, long labels, and more than three levels of classification in the rows. Put short classifications with few items in the columns, for example total, male, and female. Put the values that the reader must compare one under the other, because a reader compares down a column more easily than across a row.
2. Order the rows. Use the natural order if one exists: size classes from small to large, ages from young to old, months forward in time. Use geographic order if the data differ by region, and alphabetical order if they do not. Sort by value only if the title or the headnote says so. Put "Other" last in its group, whatever its size. Never keep the order of the source data only because it came that way.
3. Write the title in four parts, in this order: what, how it is classified, where, and when. Example: "Population by age and sex, for Chile: 2024". Put the time last, after a colon. Do not repeat "by": write "Age of the population, by race and sex". Above an analytical table, also write an action title (Step 5 of SKILL.md), and keep the four-part title under it.
4. Write a headnote in brackets under the title only for facts that apply to the whole table: the unit ("[In thousands]"), the coverage, the basis of selection, or the meaning of a symbol. Do not repeat the unit in each column heading or cell when one unit covers the table. If one column has a different unit, keep the main unit in the headnote and put the other unit in that column heading, for example "Change (%)".
5. Write the column headings. Keep them short and horizontal, never rotated. If adjacent headings start with the same words, move those words into a spanner over the columns. Put a spanner only over adjacent, related columns, and never over one column. Use three levels of headings at most. If units differ by column, put the unit in the heading, in parentheses.
6. Write the stub heading (the cell above the row labels). Name what the rows list, for example "Region and sex". Do not put the unit or notes in it.
7. Format the values in the display layer, with the formatters of the table tool. Keep the raw values in the data, so that sorting and later computation still work.
   - Right-align numbers, and give all values in a column the same number of decimals, so that the digits line up. Left-align text.
   - Add thousands separators. Use the decimal mark and separator of the audience's locale.
   - In an analytical table, round to the unit that the comparison needs and state it once in the headnote ("[In thousands of dollars]"), not as "K" in each cell. In a reference table, show full values, because readers copy them.
   - Do not show a percent change on a very small base, for example +1,253% on 25. Write "…" in the cell and state the limit in the headnote: "[Percent not shown where the base is less than 50]".
   - Use one date format in all tables, for example "Sep 16, 1970" or "1970-09-16".
   - If the trend of each row matters more than its values, add a small line chart (sparkline) in a cell at the end of the row.
8. Put totals first. A group total comes before its parts, and the parts are indented under it. The total column comes left of its parts. Label a total with the class name ("All regions"), not "Total – Total". A percent distribution shows 100.0 on the total row, also if the rounded parts add to 99.9 or 100.1.
9. Fill every cell, because a blank cell is ambiguous. Write 0 for zero. Write "…" for "not applicable". For "not available" or "suppressed", write a footnote symbol in parentheses, such as "(¹)", and give the reason in the footnote. If a total excludes a missing part, put a footnote on the total ("Excludes tablets, not available"). Do not compute a change or a percent from such a total, because it compares unlike sets.
10. Use lines only for structure: one line above the column headings, one line under them, and one line at the bottom. Add a line above a total only for a grand total. Do not draw vertical lines or a box around the table. Give each row a vertical padding of about 0.4 times the font size above and below the text, so that the rows do not look cramped: `\renewcommand{\arraystretch}{1.4}` in LaTeX, `padding: 0.4em 0.75em` on the cells in HTML, and a row height of about 1.8 times the font size in a plot library. If a block has more than 15 rows, add a blank line or light shading every 5 rows, or group the rows under headings that have a meaning.
11. Replace a group label that repeats on every row with a heading row for the group, and indent the rows under it. Do not show the index column of a dataframe.
12. Add notes at the bottom. A footnote explains one cell, row, or column. Number footnotes left to right and top to bottom, and put the symbol before a number in a cell, so that the digits stay aligned. Do not put a footnote on the title. End with "Source:" and the citation, unless your own report is the source.
13. In a reference table, show sum rows in bold, and use no other emphasis. In an analytical table, mark sum rows only by position and indentation, and give the one key cell, row, or column the emphasis of Step 4 of SKILL.md. Bold sums next to an emphasized key row compete with it for attention.

## Example

A default dataframe print of population data:

```
   region  sex     pop_2010_k  pop_2020_k  pct_chg
0  North   Male    975         1038        6.461538
1  North   Female  1005        1067        6.169154
2  South   Male    1195        1300        8.786611
3  South   Female  1235        1337        8.259109
```

The same data after the procedure:

```
Table 1. Population by region and sex: 2010 and 2020
[In thousands]
─────────────────────────────────────────────
Region and sex       2010     2020    Percent
                                       change
─────────────────────────────────────────────
All regions         4,410    4,742       7.5
  Male              2,170    2,338       7.7
  Female            2,240    2,404       7.3

North               1,980    2,105       6.3
  Male                975    1,038       6.5
  Female            1,005    1,067       6.2

South               2,430    2,637       8.5
  Male              1,195    1,300       8.8
  Female            1,235    1,337       8.3
─────────────────────────────────────────────
Source: Illustrative data.
```

The title gives what, the classification, and the time. The unit moved to the headnote. Each block starts with its total, the region no longer repeats on each row, the numbers have separators and one decimal, and no vertical lines remain.

## Gotchas

- Totals that you add (the "All regions" rows) must come from code, not from mental arithmetic. Recompute each total and percent from the raw data, then check that the parts add to the total.
- HTML and Markdown left-align numbers by default. Set right alignment for each numeric column.
- A wide table does not fit a slide or a narrow page. If the table has more columns than the medium can show, move a classification from the columns to the rows, or split the table. Do not shrink the font.
