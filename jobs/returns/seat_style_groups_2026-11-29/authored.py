# Authored dials for five brands, 29 November 2026, from the thread's dials.csv (bruv dropped: not a dial; sail NA). Sebastian ruled the five to be seated on 29 Nov 2026.
# Tech and craft seated at the thread's proposals (A Day's March 1/2, Velasca 1/3, Aurélien 2/2, Saman Amel 1/3, Stòffa 1/3).
# Saman Amel is priced in euros as shown to a US visitor (not converted), as Zilli is.
F = lambda d=1, ca=1, li=1, co=1, wo=1, sy=1: dict(denim=d, cashmere=ca, linen=li, cotton=co, wool=wo, synth=sy)
A = {}
A["A Day's March"] = dict(comfort=2, style=2, fabric=F(2,2,2,2,3,1), dur=4, forg=2, forgc=[3,2,1], fuss=1, golffice=-2,
    reg={'murica':1,'ivy':2,'prep':1,'golf':1,'status':2,'finbro':1,'ital':1,'fren':1,'briish':2,'scandi':4,'street':1,'avant':1,'weird':1,'boat':0,'racquet':0,'ski':0},
    whitet=3, logo=2, western=1, rock=1, workwear=2, outdoor=1, surf=1, shoes=3,
    why="Swedish label founded in 2014 making plain, repairable everyday staples in cotton, merino and wool, made mostly in Portugal and sold online from Sweden.", chan=['W'])
A['Velasca'] = dict(comfort=2, style=2, fabric=F(1,2,3,2,4,1), dur=4, forg=3, forgc=[3,3,1], fuss=2, golffice=-2,
    reg={'murica':1,'ivy':2,'prep':2,'golf':1,'status':2,'finbro':1,'ital':5,'fren':1,'briish':2,'scandi':1,'street':1,'avant':1,'weird':1,'boat':2,'racquet':0,'ski':2},
    whitet=2, logo=1, western=1, rock=1, workwear=2, outdoor=1, surf=1, shoes=4,
    why="Milan shoemaker that began with handmade loafers and now sells Italian-made tailoring and knitwear direct, with two stores in New York.", chan=['O','W'])
A['Aurélien'] = dict(comfort=4, style=3, fabric=F(1,3,3,3,4,2), dur=2, forg=2, forgc=[3,2,1], fuss=2, golffice=-1,
    reg={'murica':1,'ivy':1,'prep':2,'golf':1,'status':3,'finbro':1,'ital':3,'fren':2,'briish':1,'scandi':1,'street':1,'avant':1,'weird':1,'boat':4,'racquet':2,'ski':2},
    whitet=3, logo=2, western=1, rock=1, workwear=1, outdoor=1, surf=2, shoes=4,
    why="Dutch-run resort label selling fine merino, cashmere and linen leisure clothes and yacht loafers as 'smart luxury', online and in European stores.", chan=['W'])
A['Saman Amel'] = dict(comfort=3, style=3, fabric=F(1,1,1,1,1,1), dur=3, forg=5, forgc=[5,3,1], fuss=3, golffice=-2,
    reg={'murica':1,'ivy':1,'prep':1,'golf':1,'status':4,'finbro':1,'ital':3,'fren':1,'briish':1,'scandi':3,'street':1,'avant':1,'weird':1,'boat':0,'racquet':0,'ski':0},
    whitet=1, logo=1, western=1, rock=1, workwear=1, outdoor=1, surf=1, shoes=3,
    why="Stockholm tailoring house making Italian-sewn made-to-measure clothes by appointment; its online shop shows only a small silk and shoe capsule.", chan=['W'],
    band='trueLux', prices_override={'Sweater': [1200, 1200, 'EUR'], 'Shoes': [600, 800, 'EUR']})
A['Stòffa'] = dict(comfort=4, style=4, fabric=F(1,4,1,2,3,1), dur=3, forg=5, forgc=[5,2,1], fuss=2, golffice=-1,
    reg={'murica':2,'ivy':1,'prep':1,'golf':1,'status':4,'finbro':1,'ital':4,'fren':1,'briish':1,'scandi':1,'street':1,'avant':2,'weird':1,'boat':0,'racquet':0,'ski':0},
    whitet=2, logo=1, western=1, rock=1, workwear=1, outdoor=1, surf=1, shoes=3,
    why="New York label selling relaxed cashmere, wool and silk clothes made in Italy from one Grand Street store, with made-to-measure at the back.", chan=['O','W'])
