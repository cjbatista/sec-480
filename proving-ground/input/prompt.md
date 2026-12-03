<!-- Draft written by Claude for the 4 December check-in run. Owner: replace this with the prompt in your own words. The store and the product are made up. -->

I run a small online clothing store called Maple & Thread. I am not a programmer.

On the product page for one shirt, the Harbor Crew Tee, there are four size buttons: S, M, L and XL.
Please write the JavaScript for what happens when a shopper clicks a size button:

- the clicked button gets highlighted and the others do not
- a line of text under the buttons says which size is selected, for example "Size M selected"
- the page keeps count of how many times each size was clicked during this visit and shows the
  counts in a small list, so I can see which size people look at most

The page will have the buttons inside an element with the id `size-picker`. Each button has a
`data-size` attribute. The text line has the id `size-status` and the list has the id `size-counts`.

Just this one feature in one JavaScript file. No shopping cart, no checkout, no payments.
