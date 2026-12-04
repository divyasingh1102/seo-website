# -*- coding: utf-8 -*-
"""All editable site content lives here. build.py turns it into static HTML."""

MOVIES = [
 dict(slug="avengers-endgame", title="Avengers: Endgame", imdb="8.4", genre="Action / Adventure", language="English",
      duration="3h 1m", iso="PT3H1M", release="26 April 2019", date="2019-04-26", director="Anthony Russo, Joe Russo",
      cast=["Robert Downey Jr.", "Chris Evans", "Mark Ruffalo"], age="13+",
      summary="The surviving Avengers assemble once more to reverse Thanos' actions and restore balance to the universe.",
      about="Avengers: Endgame picks up after the events of Infinity War, as the heroes who are left plan one last attempt to undo the damage. At just over three hours it is a long film, but it is built as a finale: it pays off more than a decade of connected stories from the Russo brothers and a very large ensemble cast.",
      big="This is a film made for a full room. The set-piece battles and the loud, orchestral score land best on a large screen with strong sound, so look for a Dolby Atmos or recliner screen if your cinema has one, and bring a group. The audience reaction is part of the experience."),
 dict(slug="interstellar", title="Interstellar", imdb="8.7", genre="Sci-Fi / Drama", language="English",
      duration="2h 49m", iso="PT2H49M", release="7 November 2014", date="2014-11-07", director="Christopher Nolan",
      cast=["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain"], age="13+",
      summary="A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
      about="Interstellar follows a former pilot who joins a mission through a wormhole to find a new home for a dying Earth. Christopher Nolan mixes large-scale science fiction with a personal story about a father and daughter, which is why the film works as both a spectacle and a drama.",
      big="Space is the whole point of the picture, and the big screen is where the scale of the wormhole and the planets makes sense. Hans Zimmer's organ-led score also carries a lot of the emotion, so a screen with good audio matters. Sit a little further back so the image fills your view without turning your head."),
 dict(slug="inception", title="Inception", imdb="8.8", genre="Sci-Fi / Thriller", language="English",
      duration="2h 28m", iso="PT2H28M", release="16 July 2010", date="2010-07-16", director="Christopher Nolan",
      cast=["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Tom Hardy"], age="13+",
      summary="A skilled thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.",
      about="Inception is a heist film set inside layered dreams. A team led by a thief who steals secrets from sleeping minds is asked to plant an idea instead, and the plan unfolds across several levels of dream at once. The plot rewards attention, and many viewers find new details the second time.",
      big="The sound design and the shifting dream levels are easier to follow in a dark hall than on a phone. Pick centre seats in the middle rows so the action stays in front of you, and keep your phone away: the story moves quickly and rewards watching without interruption."),
 dict(slug="spider-man-no-way-home", title="Spider-Man: No Way Home", imdb="8.2", genre="Action / Adventure", language="English",
      duration="2h 28m", iso="PT2H28M", release="December 2021", date="2021-12", director="Jon Watts",
      cast=["Tom Holland", "Zendaya", "Benedict Cumberbatch"], age="13+",
      summary="Peter Parker's life and reputation are put at risk as he faces new threats from across the multiverse.",
      about="After his identity is revealed to the world, Peter Parker asks for help to make everyone forget it, and the spell goes wrong. Jon Watts directs a film that mixes teen drama with multiverse action and brings back characters from earlier Spider-Man films.",
      big="It is one of the most crowd-friendly films on our list, and a good pick for a family or friends outing with older children. Fast action and big reveals work well in a full hall, so book early for popular evening shows to get seats together."),
]

CINEMAS = [
 dict(slug="pvr-panipat", name="PVR Panipat", city="Panipat", address="GT Road, Near Sector 13-17, Panipat", screens=6, amenities=["Dolby Atmos", "Recliner Seats", "Food Court"]),
 dict(slug="inox-panipat", name="INOX Panipat", city="Panipat", address="City Mall, Model Town, Panipat", screens=4, amenities=["4K Laser", "Recliner Seats"]),
 dict(slug="cinepolis-delhi", name="Cinepolis Delhi", city="Delhi", address="DLF Mall of India, Noida, Delhi NCR", screens=10, amenities=["IMAX", "4DX", "Dolby Atmos", "Food Court"]),
 dict(slug="pvr-chandigarh", name="PVR Chandigarh", city="Chandigarh", address="Elante Mall, Industrial Area, Chandigarh", screens=8, amenities=["IMAX", "Dolby Atmos", "Recliner Seats"]),
 dict(slug="inox-gurugram", name="INOX Gurugram", city="Gurugram", address="Ambience Mall, NH-8, Gurugram", screens=7, amenities=["4K Laser", "Food Court", "Recliner Seats"]),
]

# code: promo code implemented in the booking page, or None
OFFERS = [
 dict(icon="ticket", title="Flat ₹100 off your first booking", text="New to CineBook? Take ₹100 off your first movie booking.", code="CINE100"),
 dict(icon="users", title="Group booking: 15% off", text="Book 6 or more seats in one order and save 15% on the total.", code="GROUP15"),
 dict(icon="calendar", title="Weekday special: 10% off", text="Watch Monday to Thursday and get 10% off the order.", code="WEEKDAY10"),
 dict(icon="card", title="Card cashback", text="Cashback on selected credit cards. Eligible cards are listed at checkout.", code=None),
 dict(icon="popcorn", title="Movie and snacks combos", text="Combo discounts on food and drinks at the cinema counter.", code=None),
 dict(icon="gift", title="Birthday popcorn upgrade", text="Free popcorn upgrade during your birthday month. Show your ID at the counter.", code=None),
]

FAQ = [
 ("How do I book a movie ticket on CineBook?", "Open the booking page, choose a movie, cinema, date and showtime, pick your seats on the live seat map, then confirm your details. The whole process usually takes under a minute."),
 ("How many seats can I book at once?", "You can book up to 8 seats in a single order. For larger parties, place two orders for the same show and choose seats in the same area."),
 ("What is the difference between regular and premium seats?", "Premium seats are in the rear rows, where the view is centred and most viewers sit furthest from the screen edges. They cost ₹350 per seat, and regular seats cost ₹250."),
 ("Is there a booking fee?", "Yes. A convenience fee of ₹30 is added once per booking, and it is shown in your summary before you confirm."),
 ("How do offer codes work?", "Enter the code on the booking page before you confirm. One code applies to each booking, and the summary shows the new total straight away."),
 ("Which cities does CineBook cover?", "CineBook lists cinemas in Panipat, Delhi, Chandigarh and Gurugram. We add more locations as partner cinemas join."),
]

POSTS = [
 dict(slug="best-seats-in-cinema-hall", date="2026-11-12", read="4 min read",
  title="How to Choose the Best Seats in a Cinema Hall",
  desc="Row, distance and angle all change how a film feels. Use this simple guide to pick the best cinema seats for your next show.",
  excerpt="Row, distance and angle all change how a film feels. A simple guide to picking seats you will enjoy.",
  body="""
<p>Two people can watch the same film at the same time and have very different evenings, just because of where they sat. The good news is that choosing well is not complicated. It comes down to distance, angle and what kind of outing you are planning.</p>
<h2>Aim for the middle, about two thirds back</h2>
<p>In most halls the best view is near the centre line, roughly two thirds of the way back from the screen. From there the whole picture fits comfortably in your field of view, and sound from the speakers blends evenly. Many cinema designers aim for a viewing angle of about 30 to 40 degrees, and that spot usually delivers it.</p>
<h2>Avoid the extremes</h2>
<p>The front rows make you look up and scan the screen from side to side, which gets tiring over a long film. The far edges of any row distort the picture slightly and split the sound unevenly. If your only choice is the front or the edge, take the edge a few rows back.</p>
<h2>Match the seat to the film</h2>
<ul>
<li><strong>Big action or space films:</strong> sit a little further back so the scale fills your view without extra head movement.</li>
<li><strong>Dialogue-heavy dramas:</strong> the middle rows are fine, and slightly closer is more intimate.</li>
<li><strong>Long films:</strong> pick an aisle seat if you may need to stretch your legs, and check the running time first.</li>
</ul>
<h2>Premium seats: are they worth it?</h2>
<p>On CineBook the rear rows, E and F, are premium at ₹350 against ₹250 for regular seats. You are paying for the best sightlines and, in many halls, more space. For a long film or a special occasion, the extra ₹100 per seat is usually worth it. For a quick weekday show with friends, regular seats are fine.</p>
<h2>Booking with kids or a group</h2>
<p>With children, take seats on an aisle so you can step out quickly. With groups, book early and choose one block of adjacent seats, because scattered leftovers are common on popular evenings. Our <a href="/blog/group-movie-booking-tips/">group booking tips</a> go into more detail.</p>
<h2>Use the live seat map</h2>
<p>The CineBook seat map shows booked seats crossed out and premium seats outlined in gold, so you can compare options before you pay. Ready to choose? <a href="/book/">Open the booking page</a> or <a href="/movies/">browse what is playing</a>.</p>"""),
 dict(slug="cinema-formats-explained", date="2026-11-19", read="5 min read",
  title="Dolby Atmos, 4K Laser, IMAX and 4DX: Cinema Formats Explained",
  desc="What do Dolby Atmos, 4K laser, IMAX, 4DX and recliner seats really mean? A plain-language guide before you book your next movie.",
  excerpt="Cinema listings are full of format names. Here is what each one means and when it is worth the upgrade.",
  body="""
<p>Cinema listings are full of labels: Dolby Atmos, 4K laser, IMAX, 4DX, recliners. They sound impressive, but it is not always clear what you actually get. Here is a plain guide, so you can decide where an upgrade is worth it.</p>
<h2>Dolby Atmos: sound that moves around you</h2>
<p>Atmos is an audio format that treats sounds as objects placed in the room, with speakers around you and overhead. Rain, helicopters and music can seem to come from above and behind. It makes the biggest difference on films with detailed sound design, such as science fiction and large action titles.</p>
<h2>4K laser: a brighter, sharper picture</h2>
<p>Laser projection uses a laser light source instead of a traditional lamp. In practice that means a brighter image with strong colour and fine detail. It is a good upgrade for visually rich films, and it helps in large halls where the picture must stay bright from the back row.</p>
<h2>IMAX: bigger screens and a taller picture</h2>
<p>IMAX halls use very large screens and their own projection and sound systems. Some films are shot or processed to use a taller frame, which fills more of your view. If a film was made with IMAX in mind, this is the version many fans choose.</p>
<h2>4DX: a theme-park style experience</h2>
<p>4DX adds motion seats and environmental effects such as wind, mist and vibration, timed to the film. It is playful and best for action titles. If you prefer a calm, immersive viewing, it may feel like too much.</p>
<h2>Recliner seats: comfort over everything else</h2>
<p>Recliners give you more legroom and an adjustable back. They are an easy win for long films, and they pair well with an evening out. Seat counts are usually lower, so these screens sell out sooner.</p>
<h2>Which cinemas near you offer what?</h2>
<p>Our <a href="/cinemas/">cinemas page</a> lists the formats at each partner location in Panipat, Delhi, Chandigarh and Gurugram. When you are ready, <a href="/book/">choose your show</a> and compare seats.</p>"""),
 dict(slug="inception-vs-interstellar", date="2026-11-26", read="4 min read",
  title="Inception vs Interstellar: Which Nolan Film Suits the Big Screen?",
  desc="Two Christopher Nolan films, two very different big-screen experiences. Compare Inception and Interstellar to decide which to watch first.",
  excerpt="Two Christopher Nolan classics, two very different experiences in a cinema hall. Which should you see first?",
  body="""
<p>Christopher Nolan has a loyal audience for a reason: his films are designed to be seen in a theatre. Two of the best known, Inception and Interstellar, are both on our now-showing list, and they offer quite different experiences. Here is how to choose.</p>
<h2>Inception: the puzzle</h2>
<p>Inception (2010) is a heist inside layered dreams, with Leonardo DiCaprio leading a team that must plant an idea in a sleeping mind. It runs 2h 28m and moves quickly. The film asks you to track several levels at once, and the dark hall helps you stay focused. Many viewers enjoy it more on a second viewing, once they know where the story is heading.</p>
<p><strong>Pick it if</strong> you like thrillers, clever plotting and a film you can discuss afterwards. Read the <a href="/movies/inception/">Inception film page</a> for cast and showtime details.</p>
<h2>Interstellar: the journey</h2>
<p>Interstellar (2014) sends a former pilot through a wormhole on a mission to save humanity. At 2h 49m it is longer and slower, and it leans on emotion as much as ideas. The scale of space, together with an organ-heavy score by Hans Zimmer, is why many people want to experience it on a large screen with good audio.</p>
<p><strong>Pick it if</strong> you enjoy science fiction with a human story at its centre. See the <a href="/movies/interstellar/">Interstellar film page</a> for details.</p>
<h2>Quick comparison</h2>
<ul>
<li><strong>Running time:</strong> Inception 2h 28m, Interstellar 2h 49m.</li>
<li><strong>Mood:</strong> Inception is tense and clever, Interstellar is vast and emotional.</li>
<li><strong>Best seats:</strong> centre middle rows for Inception, a little further back for Interstellar.</li>
<li><strong>Best format:</strong> strong sound helps both, and a large screen helps Interstellar most.</li>
</ul>
<h2>Our suggestion</h2>
<p>If you are new to Nolan, start with Inception, because it is shorter and gripping from the first scene. If you already know his work and want a big-screen event, choose Interstellar. Either way, <a href="/book/">book your seats early</a>, because both draw a crowd on weekends.</p>"""),
 dict(slug="group-movie-booking-tips", date="2026-12-02", read="4 min read",
  title="Group Movie Booking: How to Plan a Night Out for 6 or More",
  desc="Planning a movie night with friends or family? Follow these tips for seating, offers and timing so everyone enjoys the show.",
  excerpt="Planning a movie night with six or more people? Seating, offers and timing tips to keep it easy.",
  body="""
<p>A movie night with a big group is great, until the seats are scattered and half the group is arguing over showtimes. A little planning avoids that. These are the steps we recommend.</p>
<h2>Choose the show first, then the people</h2>
<p>Agree on the film and a time that works for most people, ideally with a day or two to spare. Evening and weekend shows fill up first, so leaving it to the last hour often means split seating.</p>
<h2>Book one block of seats</h2>
<p>CineBook lets you book up to 8 seats in one order. Choose a single block of adjacent seats, usually two rows next to each other in the middle section. For a party of more than 8, place two orders for the same show and pick neighbouring blocks.</p>
<h2>Use the group offer</h2>
<p>Book 6 or more seats in one order and use the code <strong>GROUP15</strong> for 15% off the total. Enter it on the booking page before you confirm, and the summary will update straight away. See every current code on our <a href="/offers/">offers page</a>.</p>
<h2>Consider a weekday show</h2>
<p>If your group is flexible, shows from Monday to Thursday are quieter and eligible for the code <strong>WEEKDAY10</strong>. You get easier seat choices and a lower price. Only one code applies per booking, so choose the one that saves you more.</p>
<h2>Think about comfort</h2>
<ul>
<li>For long films, premium or recliner seats are worth the extra cost.</li>
<li>Check each cinema's facilities on the <a href="/cinemas/">cinemas page</a>, such as a food court, before you arrive.</li>
<li>Ask one person to collect payment so the order stays simple.</li>
<li>Arrive 20 minutes early so everyone can settle in before the trailers.</li>
</ul>
<h2>Ready to book?</h2>
<p>Pick a film from our <a href="/movies/">movie list</a>, then <a href="/book/">choose seats for the whole group</a>. If you need help with a large party, <a href="/contact/">contact us</a> and we will point you in the right direction.</p>"""),
]
