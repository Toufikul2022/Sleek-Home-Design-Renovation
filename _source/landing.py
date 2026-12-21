"""Content for the Winnipeg service and product landing pages (imported by build.py).

Only facts already established on the site are used: services, products, colours, address,
phones and real projects. No prices, warranties, years in business or service-area claims
beyond Winnipeg are stated; add them here once the owner confirms them.
"""

LANDING = [
 dict(
  slug='kitchen-renovation-winnipeg', kind='service', parent=('services.html', 'Services'), crumb='Kitchen renovation',
  title='Kitchen Renovation Winnipeg | Cabinets & Marble Backsplashes | Sleek Home',
  desc='Kitchen renovation in Winnipeg: modern cabinets, waterproof UV marble backsplashes, fluted accents and LED lighting. Design, supply and installation.',
  h1='Kitchen renovation in Winnipeg',
  lead='Modern cabinets, a marble-look backsplash and warm lighting, designed, supplied and installed by one local team.',
  hero='kitchen-backsplash-after', service_type='Kitchen renovation',
  sections=[
   ('A modern kitchen without a full gut renovation', [
     'Kitchens date faster than any other room. Oak cabinets, busy tile and dim lighting can make a solid kitchen feel tired. We replace the parts that date, and keep what still works, so you get a modern kitchen with less disruption to your home.',
     'Because we supply the materials ourselves, from cabinets and UV marble sheets to fluted panels and lighting, everything is matched and installed by the same team.'], []),
   ('Kitchen cabinets in Winnipeg', [
     'We supply and install modern kitchen cabinetry in high-gloss, matte and wood-look finishes, paired with handles, hardware and lighting that suit the room.'],
     ['High-gloss, matte and wood-look cabinet doors', 'Coordinated handles and hardware', 'Under-cabinet LED lighting', 'Fluted accent panels for islands and ends']),
   ('Marble-look backsplashes with UV marble sheets', [
     'Instead of grouted tile, many of our kitchens use large UV marble sheets for the backsplash. The high-gloss surface is waterproof, wipes clean and has no grout lines to stain, and the sheets are much lighter and quicker to install than stone.'], []),
   ('How a kitchen project runs', [], [
     'Call or message us, then we visit to measure and talk through your style and budget',
     'We help you choose cabinets, backsplash colour, panels and lighting, and price the work clearly',
     'Materials are delivered and our team installs them, with one point of contact',
     'We finish with a walkthrough, a clean site and care advice']),
  ],
  projects=['marble-backsplash-kitchen', 'grey-marble-bathroom', 'walk-in-shower-upgrade'],
  faq=[
   ('Do you supply kitchen cabinets only, or install them too?', 'Both. You can buy cabinets and materials from us for your own installer, or we can design, supply and install the whole kitchen.'),
   ('Can UV marble sheets be used as a kitchen backsplash?', 'Yes. UV marble sheets are waterproof and easy to clean, which makes them a popular grout-free alternative to tile behind counters and cooktops.'),
   ('Do you work on kitchens across Winnipeg?', 'Yes. We are based at 597 Jackson Ave in Winnipeg and deliver materials across the city. Tell us where you are when you get in touch.'),
  ],
  related=['bathroom-renovation-winnipeg', 'uv-marble-sheets-winnipeg', 'fluted-wall-panels-winnipeg'],
 ),
 dict(
  slug='bathroom-renovation-winnipeg', kind='service', parent=('services.html', 'Services'), crumb='Bathroom renovation',
  title='Bathroom Renovation Winnipeg | Walk-in Showers & Marble Walls | Sleek Home',
  desc='Bathroom renovation in Winnipeg: walk-in showers, glass enclosures, waterproof marble-look walls, vanities and backlit mirrors. Supply and installation.',
  h1='Bathroom renovation in Winnipeg',
  lead='Walk-in showers, marble-look walls, modern vanities and lighting, finished by one hands-on Winnipeg team.',
  hero='bathroom-marble-shower-after', service_type='Bathroom renovation',
  sections=[
   ('From dated to spa-like', [
     'Tub-and-shower combinations, acrylic surrounds and tired tile quickly date a bathroom. We turn them into bright, modern bathrooms with walk-in showers, marble-look walls and better lighting.'], []),
   ('Walk-in showers and marble-look walls', [
     'Our UV marble sheets give shower and bathroom walls the look of polished marble with a waterproof, easy-clean surface and far fewer joints than tile. We pair them with glass enclosures, lit niches and fluted accent walls.'],
     ['Tub removal and walk-in shower conversions', 'Frameless and black-framed glass enclosures', 'Recessed, lit shower niches', 'Rain shower systems and plumbing fixtures']),
   ('Powder rooms and vanities', [
     'Smaller rooms deserve the same care. We update powder rooms with fluted feature walls, marble panels, round backlit mirrors and modern vanities and taps.'],
     ['Vanities, sinks and taps', 'Backlit LED mirrors', 'Fluted and marble feature walls', 'Electrical and lighting updates']),
  ],
  projects=['grey-marble-bathroom', 'walk-in-shower-upgrade', 'powder-room-vanity'],
  faq=[
   ('Are UV marble sheets suitable for showers?', 'Yes. They have a sealed, UV-cured surface that is waterproof and easy to wipe clean, which is why we use them for shower and bathroom walls.'),
   ('Can you replace a bathtub with a walk-in shower?', 'Yes. We convert tub-and-shower combinations into walk-in showers with glass enclosures, lit niches and marble-look walls.'),
   ('Do you supply plumbing fixtures?', 'Yes. We supply modern faucets, shower systems and vanity fixtures as part of a renovation, or on their own.'),
  ],
  related=['kitchen-renovation-winnipeg', 'uv-marble-sheets-winnipeg', 'feature-wall-winnipeg'],
 ),
 dict(
  slug='feature-wall-winnipeg', kind='service', parent=('services.html', 'Services'), crumb='Feature walls and TV walls',
  title='Feature Wall & TV Wall Winnipeg | Marble & Fluted Panels | Sleek Home',
  desc='Custom feature walls and TV walls in Winnipeg: marble-look media walls, fluted panels, electric fireplaces, floating consoles and LED lighting.',
  h1='Feature walls and TV walls in Winnipeg',
  lead='Marble media walls, fluted panels, fireplaces and warm LED lighting that turn a plain wall into the focal point of your home.',
  hero='living-black-marble-wall-after', service_type='Feature wall and TV wall installation',
  sections=[
   ('The fastest way to transform a living room', [
     'A feature wall changes how a whole room feels. We build full-height marble-look media walls, fluted wood or charcoal panel walls, fireplace surrounds and floating consoles, then light them so they glow in the evening.',
     'We supply the UV marble sheets and fluted wall panels ourselves, so you can mix colours and textures freely and everything is installed with clean, precise joints.'], []),
   ('What we build', [], [
     'Marble-look TV and media walls with UV marble sheets',
     'Fluted wall panels in wood, black and marble finishes',
     'Linear electric fireplace feature walls',
     'Floating, backlit TV consoles and shelving',
     'LED cove, strip and backlighting',
     'Headboard walls, hallways and office feature walls']),
   ('Choosing colours and finishes', [
     'Popular combinations include a white marble centre framed by charcoal fluted panels, a black marble wall with gold veining, or warm oak fluted panels with a white marble centre. We bring samples so you can see them in your own light.'], []),
  ],
  projects=['black-marble-media-wall', 'charcoal-fluted-living-room', 'fireplace-feature-wall', 'wood-panel-media-wall', 'dark-marble-living-room'],
  faq=[
   ('Can you plan for the TV, cables and power?', 'Yes. We plan power, cable routes and lighting as part of the feature wall design so the finished wall looks clean.'),
   ('Can fluted panels and marble sheets be combined?', 'Yes. Many of our feature walls combine a marble sheet centre with fluted panels on each side and LED lighting.'),
   ('Do you build feature walls for offices and receptions?', 'Yes. We build marble and fluted feature walls for receptions, boardrooms and corridors as well as homes.'),
  ],
  related=['uv-marble-sheets-winnipeg', 'fluted-wall-panels-winnipeg', 'commercial-renovation-winnipeg'],
 ),
 dict(
  slug='staircase-renovation-winnipeg', kind='service', parent=('services.html', 'Services'), crumb='Staircase renovation',
  title='Staircase Renovation Winnipeg | Stair Cladding & Glass Railings',
  desc='Staircase renovation in Winnipeg: replace carpet with modern stair cladding, glass balustrades, wood slat screens, marble-look walls and LED step lighting.',
  h1='Staircase renovation in Winnipeg',
  lead='Replace worn carpet and tired treads with modern cladding, glass, slats, marble-look walls and LED step lighting.',
  hero='staircase-glass-after', service_type='Staircase renovation',
  sections=[
   ('Make the staircase a feature', [
     'The staircase is one of the first things people see in a home. We replace carpet and worn treads with modern cladding, then add the details that make it a feature: a marble-look stairwell wall, vertical wood slats, a fluted divider or a frameless glass balustrade.'], []),
   ('Staircase upgrades we install', [], [
     'Stair tread and riser cladding in wood looks and white',
     'Frameless glass balustrades',
     'Vertical wood slat screens and fluted divider walls',
     'Marble-look stairwell walls with UV marble sheets',
     'Integrated LED step lighting']),
   ('Finish the floors at the same time', [
     'Many staircase projects continue into the hallway and living areas. We supply and install LVP flooring to match the treads, with proper trims and transitions.'], []),
  ],
  projects=['oak-and-glass-staircase', 'marble-staircase-wall', 'fluted-staircase'],
  faq=[
   ('Can you replace carpet on stairs with a hard finish?', 'Yes. We replace carpeted stairs with modern tread and riser cladding, often together with new railings and lighting.'),
   ('Do you install glass railings?', 'Yes. We install frameless glass balustrades as part of staircase renovations.'),
   ('Can you add lighting to the stairs?', 'Yes. Integrated LED step lighting can be added and is planned in from the start.'),
  ],
  related=['lvp-flooring-winnipeg', 'feature-wall-winnipeg', 'fluted-wall-panels-winnipeg'],
 ),
 dict(
  slug='commercial-renovation-winnipeg', kind='service', parent=('services.html', 'Services'), crumb='Commercial interiors',
  title='Commercial Renovation Winnipeg | Office & Reception Interiors | Sleek Home',
  desc='Commercial renovation in Winnipeg: reception desks, marble feature walls, boardrooms, office corridors, acoustic and fluted panels, flooring and lighting.',
  h1='Commercial renovation in Winnipeg',
  lead='Receptions, boardrooms, offices and corridors that make a strong first impression, planned around people who are still working there.',
  hero='reception-grey-marble-after', service_type='Commercial interior renovation',
  sections=[
   ('First impressions for your business', [
     'A reception or boardroom tells clients who you are before anyone speaks. We design and build marble reception desks, feature walls, fluted panel accents and corridors that feel polished and professional.'], []),
   ('Commercial work we do', [], [
     'Reception desks and marble feature walls',
     'Boardrooms and meeting rooms',
     'Office corridors and common areas',
     'Acoustic and decorative wall panels',
     'Commercial flooring and lighting']),
   ('Planned around your business', [
     'Commercial work runs to a calendar. We plan the sequence carefully and keep your space safe, tidy and usable while we work, with one point of contact from start to finish.'], []),
  ],
  projects=['grey-marble-reception', 'office-front-desk', 'office-corridor', 'office-reception-lounge', 'executive-boardroom', 'marble-reception-desk'],
  faq=[
   ('Do you work while the office is open?', 'Yes. We plan the work around people who are still using the space and keep the site safe and tidy.'),
   ('Can you supply materials for our own contractor?', 'Yes. We can supply UV marble sheets, wall panels, flooring and lighting only, with delivery in Winnipeg.'),
   ('Do you install acoustic wall panels?', 'Yes. Acoustic and decorative wall panels help boardrooms and offices sound better as well as look better.'),
  ],
  related=['feature-wall-winnipeg', 'uv-marble-sheets-winnipeg', 'lvp-flooring-winnipeg'],
 ),
 dict(
  slug='uv-marble-sheets-winnipeg', kind='product', range='uv-marble-sheets', parent=('products.html', 'Products'), crumb='UV marble sheets',
  title='UV & PVC Marble Sheets Winnipeg | 5 Colours | Sleek Home',
  desc='UV marble sheets in Winnipeg: high-gloss, waterproof marble-look wall panels in 5 colours for feature walls, backsplashes and showers. Supply or install.',
  h1='UV marble sheets in Winnipeg',
  lead='High-gloss, waterproof marble-look wall sheets in five colours, available to buy or supplied and installed by our team.',
  hero='products/uv-marble-range', service_type='UV marble sheet supply and installation',
  sections=[
   ('What are UV marble sheets?', [
     'UV marble sheets, often sold as PVC marble sheets, are lightweight wall panels with a high-gloss, UV-cured surface printed to look like natural marble. They give you the look of polished stone without its weight, cost or installation time, and the surface is waterproof and easy to clean.'], []),
   ('Where to use them', [], [
     'TV walls, media walls and fireplace surrounds',
     'Kitchen backsplashes',
     'Shower and bathroom walls',
     'Staircase walls and hallways',
     'Reception desks and commercial feature walls']),
   ('Supply only, or supply and installation', [
     'You can buy UV marble sheets from us for your own installer, with delivery in Winnipeg, or have our team install them. Sheets are fixed to a flat, prepared wall and finished with matching trims.'], []),
  ],
  projects=['black-marble-media-wall', 'marble-backsplash-kitchen', 'grey-marble-bathroom', 'marble-staircase-wall'],
  faq=[
   ('Are UV marble sheets waterproof?', 'Yes. The sealed, UV-cured surface is waterproof and easy to clean, so the sheets suit bathrooms, showers and kitchen backsplashes.'),
   ('What colours do you stock?', 'Nero Black, Pietra Grey, Graphite Vein, Calacatta White and Arabescato White. You can see samples at 597 Jackson Ave or ask us to bring them to you.'),
   ('How much do UV marble sheets cost?', 'Pricing depends on the colour, the number of sheets and trims. Call or email us with your wall size for a quote.'),
  ],
  related=['feature-wall-winnipeg', 'fluted-wall-panels-winnipeg', 'bathroom-renovation-winnipeg'],
 ),
 dict(
  slug='fluted-wall-panels-winnipeg', kind='product', range='fluted-wall-panels', parent=('products.html', 'Products'), crumb='Fluted wall panels',
  title='Fluted & Slat Wall Panels Winnipeg | Wood & Marble Finishes',
  desc='Fluted and slat wall panels in Winnipeg: Ash Grey Oak, Matte Black, Natural Oak, Gloss White Marble and Grey Marble. Supply only or supply and install.',
  h1='Fluted and slat wall panels in Winnipeg',
  lead='Fluted panels in wood and marble finishes that add depth, texture and warmth to living rooms, bedrooms and offices.',
  hero='products/fluted-room', service_type='Fluted wall panel supply and installation',
  sections=[
   ('Texture that a flat wall cannot give you', [
     'Fluted wall panels create rhythm and shadow across a wall. Choose a natural wood look for warmth or a marble look for elegance, and combine them with UV marble sheets and LED lighting for a complete feature wall.',
     'Fluted panels are often called slat wall panels or wood slat panels. We also supply slatted and acoustic wall panels for living rooms, offices and boardrooms that need better sound as well as a modern look.'], []),
   ('Where to use fluted panels', [], [
     'Either side of a marble TV wall',
     'Headboard and bedroom walls',
     'Staircase dividers and hallways',
     'Kitchen islands and accent walls',
     'Receptions, boardrooms and offices']),
   ('Supply only, or supply and installation', [
     'Buy fluted panels from us for your own project with delivery in Winnipeg, or let our team install them with trims and lighting.'], []),
  ],
  projects=['charcoal-fluted-living-room', 'wood-panel-media-wall', 'fluted-staircase', 'powder-room-vanity'],
  faq=[
   ('What finishes are available?', 'Ash Grey Oak, Matte Black, Natural Oak, Gloss White Marble and Grey Marble.'),
   ('Can fluted panels be combined with marble sheets?', 'Yes. A marble sheet centre framed by fluted panels is a classic feature wall design, often finished with LED lighting.'),
   ('Do you sell fluted panels without installation?', 'Yes. You can buy panels only, with delivery in Winnipeg, or ask for supply and installation.'),
  ],
  related=['feature-wall-winnipeg', 'uv-marble-sheets-winnipeg', 'staircase-renovation-winnipeg'],
 ),
 dict(
  slug='lvp-flooring-winnipeg', kind='product', range='lvp-flooring', parent=('products.html', 'Products'), crumb='LVP flooring',
  title='LVP Flooring Winnipeg | Waterproof Vinyl Plank | Sleek Home',
  desc='LVP flooring in Winnipeg: waterproof luxury vinyl plank in Warm Oak, Natural Light Oak, Honey Oak and Weathered Grey. Supply and installation.',
  h1='LVP flooring in Winnipeg',
  lead='Waterproof luxury vinyl plank flooring in four wood finishes, supplied and installed for living areas, basements and kitchens.',
  hero='products/lvp-room', service_type='LVP flooring supply and installation',
  sections=[
   ('Why homeowners choose LVP', [
     'Luxury vinyl plank combines the warmth of real wood with a waterproof, hard-wearing core. It is comfortable underfoot, easy to keep clean and stands up to kids, pets and daily traffic.'], []),
   ('Where LVP works best', [], [
     'Basements, where moisture rules out many floors',
     'Kitchens and open-plan living areas',
     'Bedrooms and hallways',
     'Offices and commercial spaces']),
   ('Flooring installation in Winnipeg', [
     'We prepare the subfloor, lay the planks and finish with trims and transitions. If you are renovating stairs at the same time, we match the stair cladding to the new floor.'], []),
  ],
  projects=['open-plan-lvp-flooring', 'office-corridor', 'charcoal-fluted-living-room'],
  faq=[
   ('Is LVP flooring good for basements?', 'Yes. LVP has a waterproof core, so it is a popular choice for basements, kitchens and busy family spaces.'),
   ('Which LVP colours do you carry?', 'Warm Oak, Natural Light Oak, Honey Oak and Weathered Grey.'),
   ('Do you install the flooring too?', 'Yes. We supply and install LVP flooring, including subfloor preparation, trims and transitions. You can also buy flooring only.'),
  ],
  related=['basement-renovation-winnipeg', 'staircase-renovation-winnipeg', 'kitchen-renovation-winnipeg'],
 ),
 dict(
  slug='kitchen-cabinets-winnipeg', kind='service', parent=('products.html', 'Products'), crumb='Kitchen cabinets',
  title='Kitchen Cabinets Winnipeg | Gloss, Matte & Wood-Look | Sleek Home',
  desc='Modern kitchen cabinets in Winnipeg in high-gloss, matte and wood-look finishes, with backsplashes and LED lighting. Supply only, or supply and installation.',
  h1='Kitchen cabinets in Winnipeg',
  lead='Modern cabinetry in high-gloss, matte and wood-look finishes, supplied on its own or installed as part of a complete kitchen.',
  hero='kitchen-backsplash-after', service_type='Kitchen cabinet supply and installation',
  sections=[
   ('Modern cabinets for Winnipeg kitchens', [
     'New cabinet doors change the look of a kitchen more than any other single update. We supply modern cabinetry in finishes that suit how you live and the style you want, and match it with handles, a backsplash and lighting.'], []),
   ('Finishes', [], [
     'High-gloss doors for a bright, contemporary kitchen',
     'Matte doors for a calm, modern look',
     'Wood-look doors for warmth',
     'Coordinated handles and hardware']),
   ('Complete the kitchen', [
     'Cabinets look their best with the right surroundings. Pair them with a grout-free UV marble sheet backsplash, fluted accent panels on the island and under-cabinet LED lighting.'], [
     '<a href="uv-marble-sheets-winnipeg.html">UV marble sheet backsplashes</a>',
     '<a href="fluted-wall-panels-winnipeg.html">Fluted accent panels</a>',
     '<a href="lighting-fixtures-winnipeg.html">Under-cabinet LED lighting</a>']),
   ('Supply only, or supply and installation', [
     'Buy cabinets for your own installer with delivery in Winnipeg, or let our team handle the full <a href="kitchen-renovation-winnipeg.html">kitchen renovation</a>.'], []),
  ],
  projects=['marble-backsplash-kitchen', 'wood-panel-media-wall', 'dark-marble-living-room'],
  faq=[
   ('Do you sell kitchen cabinets without installation?', 'Yes. You can buy cabinets from us for your own installer, with delivery in Winnipeg, or have our team install them.'),
   ('What cabinet finishes do you offer?', 'High-gloss, matte and wood-look cabinet doors, with coordinated handles and hardware.'),
   ('Can you match a backsplash to the cabinets?', 'Yes. We supply UV marble sheets in five colours for grout-free backsplashes and help you choose a combination that suits the cabinets.'),
  ],
  related=['kitchen-renovation-winnipeg', 'uv-marble-sheets-winnipeg', 'lighting-fixtures-winnipeg'],
 ),
 dict(
  slug='flooring-store-winnipeg', kind='service', parent=('products.html', 'Products'), crumb='Flooring store',
  title='Flooring Store Winnipeg | LVP & Laminate Flooring | Sleek Home',
  desc='Flooring in Winnipeg: waterproof LVP and laminate flooring, with samples, delivery and professional installation. Visit us at 597 Jackson Ave.',
  h1='Flooring store in Winnipeg',
  lead='Waterproof luxury vinyl plank and laminate flooring for homes and businesses, with delivery and installation across Winnipeg.',
  hero='oak-flooring-lounge', service_type='Flooring supply and installation',
  sections=[
   ('Flooring for every room', [
     'We supply flooring for living rooms, bedrooms, kitchens, basements and offices, and can install it with proper subfloor preparation, trims and transitions.'], [
     '<b>LVP (luxury vinyl plank):</b> waterproof core, realistic wood grain, ideal for basements and kitchens',
     '<b>Laminate:</b> a wood look for living areas and bedrooms']),
   ('LVP finishes in stock', [
     'Our LVP range comes in Warm Oak, Natural Light Oak, Honey Oak and Weathered Grey. See them on our <a href="lvp-flooring-winnipeg.html">LVP flooring in Winnipeg</a> page.'], []),
   ('Supply, delivery and installation', [], [
     'Buy flooring only, with delivery in Winnipeg',
     'Or supply and installation by our team',
     'Subfloor preparation, trims and transitions',
     'Stair cladding matched to the new floor']),
   ('Visit us', [
     'See samples at 597 Jackson Ave, Winnipeg, or ask us to bring them to your home so you can compare them in your own light.'], []),
  ],
  projects=['open-plan-lvp-flooring', 'office-corridor', 'charcoal-fluted-living-room'],
  faq=[
   ('What flooring do you sell in Winnipeg?', 'Waterproof LVP (luxury vinyl plank) and laminate flooring, with delivery and installation available.'),
   ('Which flooring is best for a basement?', 'LVP, because its core is waterproof. Any moisture problem should be fixed before a floor is installed.'),
   ('Do you install the flooring you sell?', 'Yes. We supply and install, including subfloor preparation, trims and transitions. You can also buy flooring only.'),
  ],
  related=['lvp-flooring-winnipeg', 'staircase-renovation-winnipeg', 'kitchen-renovation-winnipeg'],
 ),
 dict(
  slug='lighting-fixtures-winnipeg', kind='service', parent=('products.html', 'Products'), crumb='Lighting and fixtures',
  title='Lighting & Fixtures Winnipeg | LED, Pendants & Mirrors | Sleek Home',
  desc='Lighting, electrical and plumbing fixtures in Winnipeg: LED strips, pendants, sconces, backlit mirrors, switches, faucets and shower systems. Supply and install.',
  h1='Lighting and fixtures in Winnipeg',
  lead='LED strips, pendants, sconces and backlit mirrors, plus modern switches, faucets and shower systems to finish every room.',
  hero='dark-marble-media-wall', service_type='Lighting and fixture supply and installation',
  sections=[
   ('Lighting that finishes the room', [
     'Lighting is part of every space we design. LED coves, backlit consoles, lit stair treads and backlit mirrors turn a renovated room into something that glows in the evening, not just in daylight.'], []),
   ('Lighting', [], [
     'LED strip and cove lighting for feature walls, ceilings and cabinets',
     'Pendants and statement fixtures',
     'Wall sconces',
     'Backlit LED mirrors',
     'LED step lighting for staircases']),
   ('Electrical and plumbing fixtures', [], [
     'Modern switches and electrical fittings',
     'Faucets and taps',
     'Shower systems',
     'Vanity fixtures']),
   ('Supply only, or supply and installation', [
     'Buy fixtures for your own project with delivery in Winnipeg, or have them installed as part of a <a href="feature-wall-winnipeg.html">feature wall</a>, <a href="kitchen-renovation-winnipeg.html">kitchen</a> or <a href="bathroom-renovation-winnipeg.html">bathroom</a> renovation.'], []),
  ],
  projects=['fireplace-feature-wall', 'oak-and-glass-staircase', 'grey-marble-bathroom', 'executive-boardroom'],
  faq=[
   ('What lighting do you supply?', 'LED strips and cove lighting, pendants, sconces, backlit mirrors and LED step lighting.'),
   ('Do you supply plumbing fixtures as well?', 'Yes. Faucets, shower systems and vanity fixtures, on their own or as part of a renovation.'),
   ('Can you add LED lighting to a feature wall?', 'Yes. Hidden LED strips and backlighting are planned into our feature walls from the start.'),
  ],
  related=['feature-wall-winnipeg', 'bathroom-vanities-winnipeg', 'staircase-renovation-winnipeg'],
 ),
 dict(
  slug='bathroom-vanities-winnipeg', kind='service', parent=('products.html', 'Products'), crumb='Bathroom vanities',
  title='Bathroom Vanities Winnipeg | Vanities, Mirrors & Faucets | Sleek Home',
  desc='Bathroom vanities in Winnipeg with sinks, faucets and backlit LED mirrors, for bathrooms and powder rooms. Supply only, or supply and installation.',
  h1='Bathroom vanities in Winnipeg',
  lead='Modern vanities, sinks, faucets and backlit mirrors for bathrooms and powder rooms, supplied or installed by our team.',
  hero='bathroom-vanity-after', service_type='Bathroom vanity supply and installation',
  sections=[
   ('A new vanity, a new bathroom', [
     'Replacing the vanity is one of the quickest ways to modernise a bathroom or powder room. We supply the vanity, sink, faucet and mirror together so everything matches.'], []),
   ('What we supply', [], [
     'Modern vanities and sinks',
     'Faucets and vanity fixtures',
     'Round and rectangular backlit LED mirrors',
     'Fluted and marble feature walls behind the vanity']),
   ('Part of a full bathroom upgrade', [
     'A vanity pairs naturally with waterproof marble-look walls and a walk-in shower. See our <a href="bathroom-renovation-winnipeg.html">bathroom renovation in Winnipeg</a> page for complete projects.'], []),
  ],
  projects=['powder-room-vanity', 'grey-marble-bathroom', 'walk-in-shower-upgrade'],
  faq=[
   ('Do you sell vanities without installation?', 'Yes. You can buy a vanity and fixtures from us for your own installer, with delivery in Winnipeg.'),
   ('Do you supply mirrors and faucets too?', 'Yes. Backlit LED mirrors, faucets and vanity fixtures can be supplied with the vanity so everything matches.'),
   ('Can you install the vanity as part of a renovation?', 'Yes. We install vanities on their own or as part of a full bathroom renovation.'),
  ],
  related=['bathroom-renovation-winnipeg', 'lighting-fixtures-winnipeg', 'uv-marble-sheets-winnipeg'],
 ),
 dict(
  slug='basement-renovation-winnipeg', kind='service', parent=('services.html', 'Services'), crumb='Basement renovation',
  title='Basement Renovation Winnipeg | Basement Finishing | Sleek Home',
  desc='Basement renovation and finishing in Winnipeg: waterproof LVP flooring, feature walls, bathrooms, lighting and family rooms. Design, supply and installation.',
  h1='Basement renovation in Winnipeg',
  lead='Turn an unfinished or dated basement into a bright family room, home theatre, guest suite or office, with one team for design, materials and installation.',
  hero='basement-spc-flooring-after', service_type='Basement renovation and finishing',
  sections=[
   ('More living space without moving', [
     'In a Winnipeg home the basement is often the biggest unused space. Finishing it adds a family room, playroom, home theatre, gym, office or guest suite under the roof you already have.',
     'Because we supply the flooring, wall finishes and lighting ourselves, everything is chosen to work below grade and installed by the same team.'], []),
   ('What a basement project can include', [], [
     'Walls, ceilings and finishes for unfinished basements',
     '<a href="lvp-flooring-winnipeg.html">Waterproof LVP flooring</a> suited to below-grade slabs',
     '<a href="feature-wall-winnipeg.html">Feature walls and TV walls</a> for a home theatre or family room',
     '<a href="bathroom-renovation-winnipeg.html">Basement bathrooms</a> with walk-in showers and vanities',
     '<a href="lighting-fixtures-winnipeg.html">LED and recessed lighting</a> to brighten the space',
     '<a href="staircase-renovation-winnipeg.html">Staircase updates</a> so the basement feels part of the home']),
   ('Planned for below grade', [
     'Basements are cooler and can be damper than the rest of the house. We check for moisture first, recommend floors and finishes that suit the space, and plan lighting so the room feels bright without daylight.'], []),
   ('Permits', [
     'Finishing a basement can involve structural, plumbing and electrical work that may need a permit. Check with the City of Winnipeg for your project; we will help you understand what applies.'], []),
  ],
  projects=['open-plan-lvp-flooring', 'charcoal-fluted-living-room', 'walk-in-shower-upgrade'],
  faq=[
   ('Do you finish unfinished basements in Winnipeg?', 'Yes. We finish and renovate basements in Winnipeg, from walls and flooring to lighting, feature walls and bathrooms.'),
   ('What is the best flooring for a basement?', 'Waterproof LVP flooring is a popular choice because its core is not affected by water. Any moisture problem should be fixed before a floor goes down.'),
   ('Do I need a permit to finish my basement in Winnipeg?', 'It depends on the work. Structural, plumbing and electrical changes may need a permit; check with the City of Winnipeg for your project.'),
   ('Can you add a bathroom in the basement?', 'Yes. We build basement bathrooms with walk-in showers, vanities and marble-look walls.'),
  ],
  related=['lvp-flooring-winnipeg', 'bathroom-renovation-winnipeg', 'feature-wall-winnipeg'],
 ),
]
