# Evaluation + App: speaking script (about 5 minutes)

The same text is in each slide's speaker notes in `Ethan_Evaluation_App_slides.pptx`.


## Slide 1: Evaluation + App (section divider)  (10 sec)

> Thank you, Ikshit. Hi everyone, I'm Ethan. Ikshit showed which model won. In my section I'll show how good that model really is, where it works and where it doesn't, and then the app that lets anyone use it.


## Slide 2: How Accurate Is It?  (50 sec)

> First, how accurate is it? We tested the final model on 12,175 homes sold in April 2026, a month it never saw while training. So it had to price homes it had never seen, just like it would in real life.
>
> The typical error was 7.1 percent. That means half of the homes were priced within 7.1 percent of what they actually sold for. For a typical 910 thousand dollar home, that's about 64 thousand dollars.
>
> About two out of three homes were priced within 10 percent, and about seven out of eight within 20 percent. So the model is usually close, and big misses are rare.


## Slide 3: Where It Works Best  (1 min)

> Next, where does it work best? The left chart splits April homes into five price ranges. The model is most accurate on mid-priced homes, between 575 and 800 thousand dollars, at 5.5 percent. The priciest fifth, above 1.65 million, is the hardest at about 10 percent.
>
> The right chart shows counties. Riverside and San Bernardino are the easiest, under 6 percent. They have lots of similar homes selling all the time, so the model has good comparisons. Alameda in the Bay Area is the hardest at 10 percent.
>
> Homes that are very old or very large are also harder. In short: the more typical the home, the better the model does.


## Slide 4: Luxury Homes Come Out Low  (45 sec)

> We also checked whether the model leans too high or too low. Each bar shows how far off it is, on average, for one price range.
>
> For cheaper and mid-priced homes it's almost balanced. But for the priciest homes, above 1.65 million, it comes in about 4.5 percent low.
>
> The reason is that the model can't see what makes a luxury home special, like views, finishes or a renovation. So it pulls those prices toward an ordinary home. If you use it for a luxury listing, expect the estimate to be a little low.


## Slide 5: The App  (1 min)

> Now the app. The goal was that anyone can use the model without writing code.
>
> You only enter five things: living area, bedrooms, bathrooms, lot size, and the ZIP code. The ZIP code matters most. From it, the app looks up where the home is and how expensive homes there usually are.
>
> Here is what you get back: the estimated price and the price per square foot. Below the price is a box plot that shows how sure the model is. The dark line in the middle is the estimate. The green box is where half of similar homes actually sell. The thin line stretching out to 'low' and 'high' is where 9 out of 10 sell. So instead of just one number, the app gives you a realistic range, and the wider the range, the less sure the model is.


## Slide 6: Same House, Three Places  (1 min 15 sec)

> Here's my favorite example. This is the exact same house, 1,800 square feet with 3 bedrooms and 2 baths, priced in three ZIP codes.
>
> In Fresno it's about 350 thousand dollars. In San Diego, about 1.15 million. In Palo Alto, about 4.3 million. Same house, more than 12 times the price.
>
> That's the biggest lesson of our project: in California, location drives home prices more than anything else, and the model learned that.
>
> To sum up my section: the model prices typical California homes within about 7 percent, it tells you how sure it is, and it's easy to use. Its weak spot is luxury and unusual homes. Thank you, and I'll hand it over for the conclusion.


---

**If you run short:** on slide 6, add a second example, such as the same San Diego house at 3,000 sq ft.  
**If you run long:** on slide 3, skip the line about old and large homes.

**If someone asks why the app's numbers differ from the blend:** "The app runs a simpler 5-input version of the model so anyone can use it."
