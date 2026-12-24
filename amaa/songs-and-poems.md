---
layout: default
title: "Songs and Poems Quoted in the Writings of A. M. A. Ayrookuzhiel"
permalink: /amaa/songs-and-poems/
description: "A collection of songs, poems, folk compositions and verses quoted in the writings of A. M. A. Ayrookuzhiel, with details of their authorship, sources and textual variations."
categories: [A. M. A. Ayrookuzhiel]
created: 2026-12-24
homepage_featured: true
---

<style>
/* Centre the poem blocks and their text in the collection. */
.poem {
  box-sizing: border-box;
  max-width: 42rem;
  margin: 1.5rem auto;
  text-align: center;
}

.poem p {
  text-align: center;
}
</style>


{% include under-construction.html %}

Songs and poems play an important role in the writings of [A. M. A. Ayrookuzhiel](/amaa/). Drawing from literary, devotional and folk traditions across different regions and languages, he uses them to illuminate questions of caste, social inequality, human dignity, religious authority and liberation. Some give voice to the experiences, struggles and aspirations of communities subjected to social exclusion; others challenge caste distinctions, question established religious practices and affirm the shared humanity of all people. These compositions also preserve elements of oral and cultural traditions that might otherwise remain scattered across his writings. This collection brings together the songs, poems, verses and folk compositions quoted in his work, documenting their authorship, sources, contexts and textual variations wherever these can be established. The collection is a work in progress and will continue to develop as further writings are examined.


## Methodology

This collection is being developed book by book. For each book, we study the texts, identify the songs, poems, verses and folk compositions quoted in them, and compile and group the material by composition. Where a composition appears in more than one text, its different appearances and versions are brought together.

We began with [*Essays on Dalits, Religion and Liberation*](/amaa/edrl/), from which we have examined eleven essays and compiled and grouped the songs and poems found in them. We have also completed our examination of [*Essays on Dalits, Religion and Liberation II*](/amaa/edrl-ii/) and incorporated the compositions identified in that book.

The collection as a whole remains a work in progress. We will continue examining Ayrookuzhiel's writings and adding relevant compositions as the work proceeds.


<section class="song-finder" aria-labelledby="song-finder-heading">
  <h3 id="song-finder-heading">Find a Song or Poem</h3>

  <div class="song-finder__search" role="search" aria-label="Search songs and poems">
    <label for="song-search-input">Search the collection</label>
    <input type="search" id="song-search-input" placeholder="Search titles, poem lines, authors, languages or sources" autocomplete="off">
  </div>

  <div class="song-finder__filters">
    <div>
      <label for="song-filter-author">Author</label>
      <select id="song-filter-author">
        <option value="">All authors</option>
      </select>
    </div>
    <div>
      <label for="song-filter-language">Original language</label>
      <select id="song-filter-language">
        <option value="">All languages</option>
      </select>
    </div>
    <div>
      <label for="song-filter-form">Form</label>
      <select id="song-filter-form">
        <option value="">All forms</option>
      </select>
    </div>
    <div>
      <label for="song-filter-book">Source book</label>
      <select id="song-filter-book">
        <option value="">All books</option>
      </select>
    </div>
    <div>
      <label for="song-filter-essay">Source essay</label>
      <select id="song-filter-essay">
        <option value="">All essays</option>
      </select>
    </div>
    <div>
      <label for="song-group-by">Group matching results by</label>
      <select id="song-group-by">
        <option value="">No grouping</option>
        <option value="author">Author</option>
        <option value="original_language">Original language</option>
        <option value="form">Form</option>
        <option value="source_book">Source book</option>
        <option value="source_essay">Source essay</option>
      </select>
    </div>
  </div>

  <p class="song-finder__note">The language filter refers to the original language where it is established. The quoted text may be in translation. Uncertain or unavailable details are left unidentified rather than guessed.</p>

  <div class="song-finder__actions">
    <p id="song-search-status" role="status" aria-live="polite">Loading the collection index...</p>
    <button type="button" id="song-filter-clear">Clear search and filters</button>
  </div>
  <div id="song-search-results" class="song-search-results" aria-label="Matching compositions"></div>
  <noscript><p>Search and filters require JavaScript. All compositions remain available below in the collection.</p></noscript>
</section>

<script type="application/json" id="songs-poems-index">{{ site.data.songs_and_poems | jsonify }}</script>
<script src="{{ '/assets/js/songs-and-poems.js' | relative_url }}" defer></script>

<style>
.song-finder {
  box-sizing: border-box;
  margin: 1.5rem 0 2rem;
  padding: 1.1rem;
  border: 1px solid var(--border-sub, #d8dee4);
  border-radius: 8px;
  background: var(--bg-surface, #ffffff);
  color: var(--text-main, #1a1a1a);
}

.song-finder h3 {
  margin-top: 0;
}

.song-finder label {
  display: block;
  margin-bottom: 0.3rem;
  font-weight: 600;
}

.song-finder__search {
  margin-bottom: 1rem;
}

.song-finder input,
.song-finder select {
  box-sizing: border-box;
  width: 100%;
  min-height: 44px;
  padding: 0.6rem 0.7rem;
  border: 1px solid #6b7280;
  border-radius: 5px;
  background: #ffffff;
  color: #1f2937;
  font: inherit;
}

.song-finder__filters {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.85rem 1rem;
}

.song-finder__note {
  margin: 0.8rem 0 0;
  color: #444444;
  font-size: 0.92rem;
}

.song-finder__actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-top: 1rem;
}

.song-finder__actions p {
  margin: 0;
  color: #444444;
}

#song-filter-clear {
  min-height: 44px;
  padding: 0.55rem 0.9rem;
  border: 1px solid #1f5fbf;
  border-radius: 5px;
  background: #1f5fbf;
  color: #ffffff;
  font: inherit;
  font-weight: 600;
  cursor: pointer;
}

#song-filter-clear:hover {
  background: #184c99;
  border-color: #184c99;
}

.song-finder input:focus-visible,
.song-finder select:focus-visible,
#song-filter-clear:focus-visible {
  outline: 3px solid #1f5fbf;
  outline-offset: 3px;
}

.song-search-results {
  margin-top: 0.8rem;
}

.song-search-group {
  padding-top: 0.5rem;
  border-top: 1px solid var(--border-sub, #d8dee4);
}

.song-search-group h4 {
  margin: 0.6rem 0 0.25rem;
}

.song-search-group ul {
  margin: 0.25rem 0 0.8rem;
  padding-left: 1.3rem;
}

.song-entry {
  scroll-margin-top: 5rem;
}

.song-entry[hidden] {
  display: none !important;
}

@media (max-width: 640px) {
  .song-finder {
    padding: 0.85rem;
  }

  .song-finder__filters {
    grid-template-columns: minmax(0, 1fr);
  }

  .song-finder__actions {
    align-items: stretch;
    flex-direction: column;
  }

  #song-filter-clear {
    width: 100%;
  }
}

@media (prefers-reduced-motion: reduce) {
  .song-finder *,
  .song-search-results * {
    scroll-behavior: auto !important;
    transition: none !important;
  }
}
</style>

## Songs and Poems

### Bhagavad Gita 10.20–31 {#gita-10-20}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
I am the self established in the heart of all contingent beings;  
I am the beginning, the middle,  
and the end of all contingent beings too.  
Among the Adityas I am Vishnu, among the lights the radiant sun,  
Among Yaksha-rakshasam, Kuber  

Among mountains, I am Meru  
Among Siddhas Kapila  
Among the serpents I am Vasuki  
Of Naga-serpents I am Ananta  
Among the Demons I am Prahlada  
Among the water monster I am the crocodile  
Among the rivers I am the Ganges
</div>

**Where it appears:** ["A Proposal for the Study of the Religious Heritage of the Dalits: Some Methodological Considerations"](/amaa/proposal-study-religious-heritage-dalits/), under "Objects of Worship". Ayrookuzhiel reproduces this extract in the main text and identifies its source in footnote 3.

**Translation cited by the author:** R. C. Zaehner, *The Bhagavad-Gita* (Oxford: The Clarendon Press, 1969), Chapter 10, verses 20–31, pp. 297–299.

**Original Sanskrit (Chapter 10, verses 20–31)**

The following Sanskrit text is supplied as additional reference material. It is not reproduced in Ayrookuzhiel's essay. The English extract above is the wording quoted by the author.

<div class="poem" markdown="1">
अहमात्मा गुडाकेश सर्वभूताशयस्थितः ।  
अहमादिश्च मध्यं च भूतानामन्त एव च ॥ १०-२० ॥

आदित्यानामहं विष्णुर्ज्योतिषां रविरंशुमान् ।  
मरीचिर्मरुतामस्मि नक्षत्राणामहं शशी ॥ १०-२१ ॥

वेदानां सामवेदोऽस्मि देवानामस्मि वासवः ।  
इन्द्रियाणां मनश्चास्मि भूतानामस्मि चेतना ॥ १०-२२ ॥

रुद्राणां शङ्करश्चास्मि वित्तेशो यक्षरक्षसाम् ।  
वसूनां पावकश्चास्मि मेरुः शिखरिणामहम् ॥ १०-२३ ॥

पुरोधसां च मुख्यं मां विद्धि पार्थ बृहस्पतिम् ।  
सेनानीनामहं स्कन्दः सरसामस्मि सागरः ॥ १०-२४ ॥

महर्षीणां भृगुरहं गिरामस्म्येकमक्षरम् ।  
यज्ञानां जपयज्ञोऽस्मि स्थावराणां हिमालयः ॥ १०-२५ ॥

अश्वत्थः सर्ववृक्षाणां देवर्षीणां च नारदः ।  
गन्धर्वाणां चित्ररथः सिद्धानां कपिलो मुनिः ॥ १०-२६ ॥

उच्चैःश्रवसमश्वानां विद्धि माममृतोद्भवम् ।  
ऐरावतं गजेन्द्राणां नराणां च नराधिपम् ॥ १०-२७ ॥

आयुधानामहं वज्रं धेनूनामस्मि कामधुक् ।  
प्रजनश्चास्मि कन्दर्पः सर्पाणामस्मि वासुकिः ॥ १०-२८ ॥

अनन्तश्चास्मि नागानां वरुणो यादसामहम् ।  
पितॄणामर्यमा चास्मि यमः संयमतामहम् ॥ १०-२९ ॥

प्रह्लादश्चास्मि दैत्यानां कालः कलयतामहम् ।  
मृगाणां च मृगेन्द्रोऽहं वैनतेयश्च पक्षिणाम् ॥ १०-३० ॥

पवनः पवतामस्मि रामः शस्त्रभृतामहम् ।  
झषाणां मकरश्चास्मि स्रोतसामस्मि जाह्नवी ॥ १०-३१ ॥
</div>

**Sanskrit text reference:** [Heritage IIT Kanpur - Śrīmad Bhagavad Gītā, Chapter 10](https://heritage.iitk.ac.in/SBG/10.20).

### Tirumular: "Mankind is one and God is one" {#tirumular-mankind-one}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Mankind is one and God is one.
</div>

**Where it appears:** ["Religious Legitimation and Delegitimations of Social Relations of Power (of Caste): The Case of the Dalits in Historical Perspective"](/amaa/religious-legitimation-delegitimations-social-relations-power/), in the discussion of the South Indian Siddhar tradition.; and ["Dalit Theology: A Movement of Counter-Culture"](/amaa/dalit-theology-movement-counter-culture-full-text/), where the composition is quoted.

**Source cited by the author:** K. Kailaspathy, "The Writings of the Tamil Siddhas", in *Saints, Studies in the Devotional Tradition of India*, edited by Karine Schomer and W. H. McLeod, pp. 385–411 (footnote 17). Ayrookuzhiel attributes the line to Tirumular.

### Sivavakkiyar: Verse 10 {#sivavakkiyar-verse-10}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Who is an untouchable woman  
and who is a Brahmin woman?

Is there any mark put on their  
flesh, skin or bone?

Is the sexual desire of the  
untouchable woman different  
from that of the Brahmin woman?

The difference between an  
untouchable woman and Brahmin woman  
is only in your mind.
</div>

*Editorial note: The line breaks have been introduced for presentation in this collection. The wording and content of the quoted verse have not been changed.*

**Where it appears:** ["Religious Legitimation and Delegitimations of Social Relations of Power (of Caste): The Case of the Dalits in Historical Perspective"](/amaa/religious-legitimation-delegitimations-social-relations-power/), in the discussion of the South Indian Siddhar tradition.; and ["Dalit Theology: A Movement of Counter-Culture"](/amaa/dalit-theology-movement-counter-culture-full-text/), where the composition is quoted.

**Source cited by the author:** Ta Koventan, *Cittar Patalkal* (Siddar Songs), Pumpuhar Prasaram, Madras, 1976, verse 10, p. 4, as quoted by Eugene F. Irschick, *Tamil Revivalism in the 1930s*, Cre-A, Madras, p. 14 (footnote 18). Ayrookuzhiel attributes the verse to Sivavakkiyar.

### Tirukkural: Selected Verses {#tirukkural-selected-verses}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
*People without love think only of themselves;*  
*People who have love free themselves of themselves for the sake of others.*  
*Heaven and earth are not enough reward for a friendly service that is given without any thought of gain.*  
*The joy of the revengeful lasts but a single day, but the peace lover's joy lasts forever.*  
*Those who fast and mortify themselves are great, but greater are they who forgive wrong doing.*  
*This is wisdom supreme: do not repay with evil, for the evil done to you.*
</div>

**Where it appears:** ["Religious Legitimation and Delegitimations of Social Relations of Power (of Caste): The Case of the Dalits in Historical Perspective"](/amaa/religious-legitimation-delegitimations-social-relations-power/), in the discussion of the Tirukkural and the Tamil literary tradition.

**Source cited by the author:** *The Tirukkural*, in Tamil, with English translations by G. U. Pope, W. H. Drew, J. Lazarus and F. W. Ellis, South India Saiva Siddhanta Works Publishing Society, Tinnevelly, 1962 (footnote 19). The essay does not identify which translator supplied each of the selected passages.

### Pottan Teyyam Dance Song {#pottan-teyyam-dance-song}

This entry brings together the shorter extract quoted in "Religious Legitimation and Delegitimations of Social Relations of Power (of Caste)" and the two versions reproduced in "Chinna Pulayan: The Dalit Teacher of Sankaracharya". The texts are kept distinct because the essays reproduce different selections and textual forms.

#### Extract quoted in "Religious Legitimation and Delegitimations of Social Relations of Power (of Caste)"

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
"Give way, give way, Chinna Pulaya."  
But out came the retort.  
"I have my child on my arm  
And pot of toddy on my head  
On one side of the road  
You see the thorn.  
On the other side, you see the thicket  
How can then we give way?  
When Chovar rides an elephant  
We ride a buffalo,  
If so, why quarrel over caste?  
When your body or ours is hurt  
It is human blood that gushes out.  
The blood is the same  
Why then quarrel over caste?

When Chovar wears a garland of lotus  
We wear a garland of Poothali  
When Chovar dances holding the bronze idol  
We dance holding vessels of prawns  
And the rice they eat, and the rice we eat  
Isn't it of the same stuff?  
Why then, do Chovars quarrel over caste distinctions?  
Suppose Chovar and we break a coconut shan't we find inside the same kernel?  
The knives of the Chovar are sharp  
And so also are our knives.  
When you are wounded blood comes out  
When we are wounded blood comes out  
When we are wounded too blood comes out  
Why then do they quarrel over caste distinctions?

We planted a plantain tree  
In the heap of refuse.  
With the fruit thereof  
You make offerings to God  
Yes, we planted a Tulasi  
In the heap of refuse.  
With the leaves and flowers thereof  
You make offerings to God.  
If so what distinctions are there  
Between us?

The time when they planted  
Thirty-three trees,  
Three trees didn't flourish  
But I remember  
The flower of the trees,  
If so what difference is there between them and us?  
When a boat comes from the other bank to this bank,  
Another boat goes from here to the other bank.  
Aren't we too going in the same boat?  
The boat will move  
Whether it be you who row, or whether it be we.  
If so what difference is there?  
As we cross the river and reach the other side  
We may see a Valluvan in bliss."
</div>

**Where it appears:** ["Religious Legitimation and Delegitimations of Social Relations of Power (of Caste): The Case of the Dalits in Historical Perspective"](/amaa/religious-legitimation-delegitimations-social-relations-power/), in the discussion of the traditional untouchable communities, point 1. Ayrookuzhiel introduces this as part of the dance song of Pottan.

**Source cited by the author:** A. M. A. Ayrookuzhiel, *The Sacred in Popular Hinduism*, CISRS–CLS, 1983, pp. 179–180 (footnote 22).

#### The Song of God Pottan – Pulaya Version

**As reproduced by A. M. A. Ayrookuzhiel in "Chinna Pulayan: The Dalit Teacher of Sankaracharya"**

The essay first gives an introductory announcement associated with the song. Ayrookuzhiel notes that the preceding narrative introduction is prose and may have been added later; the following announcement is reproduced in verse in the essay.

**Introductory announcement**

<div class="poem" markdown="1">
Bearer of the Moons<sup>5</sup>  
Circling down from Kailasa  
Wearing a Kolam  
That bemuses the spectators  
Came down to the land of hills  
In the company of Pulamarut<sup>6</sup>  
And his mother Pulachamundi<sup>7</sup>  

At first he entered the place  
Kondath Thummikkara  
And saw the festival there and  
Pottan Teyyam dancing  
In the form of Kolam (effigy)  
He went to the Kottams<sup>8</sup>  
At Kayyath and Kavubayyu  

And at many other places  
He received the offerings  
Made by the Pathillam Pulayar  
And with his wife he entered  
The gate of Pulingoth  
Granted the Nair there  
The privileges to celebrate His festival
</div>

**Invocation to Pottan**

<div class="poem" markdown="1">
Oh, Pottan Teyyam who brings relief  
To all the sufferers  
Come into this place  
Receive the rites and  
Make this Kolam Dance effective  
Kindly ward off all epidemics  
And shower blessings upon us  
And destroy all mischievous enemies  
In my heart no support but God  
I bow to your Lotus Feet  
Remove my afflictions
</div>

**Varavil: Praise and prayer**

<div class="poem" markdown="1">
Grow in strength, O Lord  
Grow, Grow, Grow in strength  
Let the rice offered at first grow  
Let the burning lamp glow  
Let the village prosper, the world prosper  
Let the state prosper, the city prosper  
Let this one Pandal in the village prosper  
Let the Pandal and the Gate prosper  
Let the house and pedestal prosper  
Let the hall for Ganapathy prosper  
Let the four bulls for Saraswathi prosper  
Let Ponnan and Poliyan, Manian and Manikandan prosper
</div>

**The agricultural community and Pottan**

<div class="poem" markdown="1">
Ponnan came, and Poliyan came  
Manian came, and Manikandan came  
Ponnan in the left Poliyan in the right  
Manian in the left Manikandan in the right  

We ploughed seven times  
With the yoke that is Ganapathy  
And plough-shaft that is Saraswathi  
We sowed the wet land Vayanad  
No seed is needed, no nurture needed  
The wet lands yield good crop  
By itself  

No one to chase away the birds  
No one to tend the cattle  
Who watches over the crop?  
It is the Pottan who guards the crop
</div>

**The Chinnapulayan–Chovar exchange**

<div class="poem" markdown="1">
As he kept watch on the wet land,  
From the distance comes a Chovar (Ezhava)  
There is with him a Machurer  
And another, it is an Elango (Nair)  
Along with Elango is a Thandyan  
With the Thandyan is a Koil  
As they saw Pottan  
On the bund of the wet land,  
The Chovar sternly said to him  
"Give way, give way Chinnapulaya  
Give way, give way Chinnapulaya"  

But out came the retort  
"I have my child on my arm  
And a pot of toddy on my head  
On one side of the road  
You see the thorn  
On the other side, you see the thicket  
How can then we give way?  
When the Chovar rides the elephant  
We ride the buffalo  
If so, why quarrel over caste,  
When your body or ours is wounded  
It is the same blood that gushes out.  
Why then quarrel over caste?  
When Chovar wears a garland of lotus  
We wear a garland of Poothali  
When Chovar dances holding the bronze idol  
We dance holding vessels of prawns.  
And the rice you cook, and the rice we cook  
Is the same  
Why you Chovar quarrel over caste?  
Suppose Chovar and we break a coconut  
Shan't we find inside the same kernel?  
The knives of the Chovar are sharp  
And also are our knives.  
When you are wounded blood comes out  
When we are wounded blood comes out  
Why you Chovar quarrel over caste?  
We planted a plantain tree  
In the rubbish heap  
With the fruit thereof  
You make offering to god.  
Yes, we planted a Tulasi  
In the rubbish heap  
With the same Tulasi  
You make offerings to god.  
Why then distinctions  
Between us."
</div>

**The thirty-three trees**

<div class="poem" markdown="1">
In that time they planted  
Thirty-three trees  
Three trees<sup>10</sup> did sprout of them  
But I have in hand  
The flower of the trees.  
If so what difference, Oh Chovar?
</div>

**The boat and Valluvan**

<div class="poem" markdown="1">
When a boat comes from the other bank to this bank  
Another boat goes from here to the other bank.  
Isn't it in the same boat you go  
Isn't it in the same boat we go  
If you row, the boat will move  
If we row, the boat will move<sup>12</sup>  
If so what difference, O Chovar?  
As we cross the river and reach the other shore  
We may see Valluvan in bliss  
As we see him pleased with flowers  
And food offerings made at Managing  
And at the different Kottams  
At Kayyath, Muyyath, Kyumboyyu  
Mungath, MuZhangath, Pattani and Parangi,  
Oh gods come again to hear the praises  
Come Marut, Pottan and Chamundi of the Pulayas.
</div>

**The Chala: The human body as a dwelling**

<div class="poem" markdown="1">
He made beautifully this Chala long ago  
There are four pillars<sup>13</sup> of equal length  
Measured by the master  
At the four corners.  
On either side are the beams  
This Chala has nine<sup>14</sup> doors  
And in addition there are two<sup>15</sup> doors  
One of exit, one for entrance.  
With rafters<sup>16</sup> joined and firmed up to the long beam<sup>17</sup>  
They are covered with ninety-six<sup>18</sup> coconut leaves  
The leaves are further covered with grass  
And it is roofed with tile.<sup>19</sup>  

What may be its main prop  
Is that it is strengthened with fifty-one<sup>20</sup> nails  
Now, who are to inhabit this house?  
Twenty-one thousand and six-hundred Pulayas  
When will this house collapse  
No one knows when?
</div>

**Concluding appeal to Pottan**

<div class="poem" markdown="1">
Oh Chovar of Vayanad, the Kuttan<sup>21</sup> is on the field  
Let it graze on the crop of the field  
Oh, Pottan do not kill my Kuttan  
Be pleased with my offerings  
As with the offerings made by  
The Ettukuttam Pathillam Pulayar  
Oh - Pottan accompanied  
By the Pottan Teyyam, Pula Marut and Pula Chamundi  
Come, O Come.
</div>

**Where it appears:** ["Chinna Pulayan: The Dalit Teacher of Sankaracharya"](/amaa/chinnapulayan-the-dalit-teacher-of-sankaracharya/), under "The Song of God Pottan – Pulaya Version".

**Source cited in the essay:** The introductory announcement is referenced to *Kerala Bhasha Garungal*, compiled by Chirakkal T. Balakrishnan Nair (Trichur: Kerala Sahitya Academy, 1976), translated by Paul Chirakkarode and Abraham Ayrookuzhiel (footnote 5). The essay does not give a separate bibliographic citation for each of the remaining Pulaya-version sections reproduced above. Explanatory notes 6–21 are in the source essay.

**Editorial note:** Ayrookuzhiel suggests that the Chala passage may have originated as an independent Dalit song before becoming part of the Pottan worship song. It is retained here as a section of the Pulaya version because that is how the essay presents it.

#### The Song of God Pottan – The Brahminised Version

**As reproduced by A. M. A. Ayrookuzhiel in "Chinna Pulayan: The Dalit Teacher of Sankaracharya"**

**Sankaracharya's address to the Chandala**

<div class="poem" markdown="1">
The sage asked the low caste<sup>23</sup>  
To get out of the way,  
"You, Chandala (low born)  
Haven't you the sense  
To recognise the learned from a distance  
Those who belong to any  
Of the four castes,  
To sense the gait of a Brahmin  
Instantly?

"You have no knowledge of time  
The past, the present and the future  
You have no caste  
You are beyond law,  
You don't wash  
You smell of fish and beef  
Doing Theology  
With Poetic Traditions of India  
You are naturals  
With no knowledge of God."

"You seem bent upon  
Obstructing our path  
Abandon reckless ventures  
You ignoramus,  
With no idea of higher knowledge."

"You so mean, devil of the first water  
Get out of the way  
If you plan to defy,  
You shall be treated  
To a sound beating.  
Don't be standing on the path  
You evil minded man."
</div>

**The Chandala's reply**

<div class="poem" markdown="1">
At this the chandala in reply  
Asked the learned scholar  
"What do you mean by the path,  
And who should get himself out of the path?"

"Can you discriminate between  
Truth and Untruth  
The perennial and the ephemeral,  
The sacred and the profane  
The clean conscience and the unclean."

"The female and the eunuch  
The abstract and the concrete  
The learned and the low born?  
Please show us the path of justice  
In what respects do  
We differ, If you are omniscient  
Please tell us."

"Senses are five, six and nine,  
Elements are five,  
Mandala's are three, Eshanas (desires) are three  
Dushanas (Evils) are three  
Gods are three, bodies are three  
Nerves are three.  
States (of sleep, dream and awakeness) are three  
Pranas (life-breaths) are five  
Upapranas (sub-life-breaths) are seven  
Adharas (bases) are six  
Kosas (cells) are five  
Dadhus (constituents of the body) are seven.  
Is it with full knowledge of these  
That you ordered us out?  
Cut our bodies and see.  
Any difference of colour in the blood of a Brahmin  
and mine?

The inviolable master  
Who has rid himself of the burden  
Of the rope of desire,  
Stands in the heart of Advaita.  
It lights itself in you and me,  
In this earth and in the sky.  
If you could reach the original centre,  
And through its nervous system,  
Cross the six centres,  
And ascend up to the cranium-lotus,  
And from there merge  
In the central nerve (that leads from the original  
Centre to the Brahma Randra)  
You reach the sphere of the moon  
And drink nectar,  
You experience sheer ecstasy  
And the sense of duality dissolves,  
And you experience non-duality.

You know not yourself, and yet  
You are cross with me.  
It is a matter of pity  
That you have asked me to get away.  
Poor me, holding the pot of toddy on my head  
And managing a little family.

See, on either side  
There are woods of thorn  
And things movable and immovable;  
God is the essence of all.  
With thoughts of his glories in mind  
How may you ask us  
To move out? How may you abuse us?  
Darkness of ignorance  
Clouds your mind  
Or else, you would not have erred this way.

Your shouts asking us to give way  
Sprang out of pride of the flesh  
Should we tremble at these shouts  
And take to our heels  
The moon on its way across the sky  
Reflects itself in the water in the earthen pot  
As bright as in a golden pot.  
He who frees himself from the pride of flesh  
Has no cause to outrage me.  
He who is clean of heart and thought  
Is not likely to talk low in this manner."
</div>

**Sankara's realisation**

<div class="poem" markdown="1">
As Sankara heard the talk of the low born  
He knew that the man was no low born  
The realisation came to him  
That he was the destroyer of the God of Lust  
He fell upon his feet  
And with piety praised him high.
</div>

**Where it appears:** ["Chinna Pulayan: The Dalit Teacher of Sankaracharya"](/amaa/chinnapulayan-the-dalit-teacher-of-sankaracharya/), under "The Song of God Pottan – The Brahminised Version".

**Source cited by the author:** *Kerala Bhasha Ganangal*, compiled by Chirakkal T. Balakrishnan Nair (Trichur: Kerala Sahitya Academy, 1976) (footnote 23).

**Textual note:** This is the Brahminised variant in which the Pulaya version's Chinnapulayan and Chovar are replaced by Chandala Siva and Sankaracharya. It is presented separately and is not conflated with the Pulaya version.

### Madiga Ritual Song {#madiga-ritual-song}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
"We have now severed both caste and family connections.  
We have joined together both ruling caste and servant.  
We desire to be saved by the Guru. This is the time."
</div>

**Where it appears:** ["Religious Legitimation and Delegitimations of Social Relations of Power (of Caste): The Case of the Dalits in Historical Perspective"](/amaa/religious-legitimation-delegitimations-social-relations-power/), in the account of the Sakti worship ritual among the Madigas.

**Source cited by the author:** Emma Rauschenbusch-Clough, *While Sewing Sandals or Tales of a Telugu Pariah Tribe*, Hodder and Stoughton, London, 1899, pp. 104–195 (footnote 23). The essay identifies these words as a song sung by the participants during the ritual.


### V. L. Kalekar: "I reject your culture" {#vl-kalekar-reject-culture}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
I reject your culture  
I reject your Parmeshwar-centred traditions  
I reject your religion-based literature.
</div>

**Where it appears:** ["Dalits' Challenges to Religious Systems — A People Ignored by Church History"](/amaa/dalits-challenges-religious-systems/), under "The Cultural Expression of the Movement is Anti-Brahminism".; and ["Dalit Theology: A Movement of Counter-Culture"](/amaa/dalit-theology-movement-counter-culture-full-text/), where the composition is quoted; and ["The Ideological Nature of the Emerging Dalit Consciousness"](/amaa/the-ideological-nature-of-the-emerging-dalit-consciousness/), where the composition is quoted.

**Source cited by the author:** V. L. Kalekar, quoted in Barbara Joshi, *Untouchable: Voice of the Dalit Liberation Movement* (New Delhi: Select Book Service Syndicate). The essay gives no page number (footnote 13).

### Siddalingaiah: "Thousands of Rivers" {#siddalingaiah-thousands-of-rivers}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
They rushed and flowed like water  
when my people began to speak  
......  
(description of Dalit Revolution and change)  
......  
Vedas, Puranas, Shastras and godown of guns  
floated like leaves and garbage  
and were carried to the sea  
for the sea-like struggle. (Thousands of Rivers).
</div>

**Where it appears:** ["Dalits' Challenges to Religious Systems — A People Ignored by Church History"](/amaa/dalits-challenges-religious-systems/), under "The Cultural Expression of the Movement is Anti-Brahminism"; and ["The Ideological Nature of the Emerging Dalit Consciousness"](/amaa/the-ideological-nature-of-the-emerging-dalit-consciousness/), where the composition is quoted.

**Source cited by the author:** Siddalingaiah, *Thousands of Rivers*, translated from Kannada by Sumatindra Nadig, published in *Deccan Herald Weekly Magazine*, Sunday Herald, 6 January 1980 (footnote 14).

### Siddalingaiah: "Dalitaru Baruvaru" {#siddalingaiah-dalitaru-baruvaru}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Dalitaru baruvaru dari bidi  
Dalitara kaige rajya kodi  
The Dalits are coming, give way, give power to their hands  
......  
(how)  
Brushing aside gods and gurus to dunghill  
Pushing ministers and legislatures to gutter,  
Dalits went in procession on the way  
They themselves found.  

................  
................  

holding torch in the hands  
sparks a revolution in the eyes  
exploded the burning charcoal  
they became thorns  
to the bush of caste and religions  
they became sky to the seven oceans  
that swallowed them  
Dalits killed the Hindu religion  
did not leave landlords  
No lenience to any one.....
</div>

**Where it appears:** ["Dalits' Challenges to Religious Systems — A People Ignored by Church History"](/amaa/dalits-challenges-religious-systems/), under "The Cultural Expression of the Movement is Anti-Brahminism"; and ["The Ideological Nature of the Emerging Dalit Consciousness"](/amaa/the-ideological-nature-of-the-emerging-dalit-consciousness/), where the composition is quoted.

**Source cited by the author:** Siddalingaiah, "Dalitaru Baruvaru", in *Dali Songs*, p. 14 (Hosadikku Prakashana, S. A. Vani Institute of Commerce, Journalists Colony, Bangalore 560 002), translated from Kannada by A. Lakshman Rao Kadam (footnotes 15–16).

### Buddha: Vasalasutta, Verse 21 {#buddha-vasalasutta-21}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Not by birth does one become an outcaste  
Not by birth does one become a Brahmana,  
By deeds one becomes an outcaste  
By deeds one becomes a Brahmana.
</div>

**Where it appears:** ["Dalits' Challenges to Religious Systems — A People Ignored by Church History"](/amaa/dalits-challenges-religious-systems/), under "The Cultural Expression of the Movement is Anti-Brahminism".; and ["Dalit Theology: A Movement of Counter-Culture"](/amaa/dalit-theology-movement-counter-culture-full-text/), where the composition is quoted; and ["The Ideological Nature of the Emerging Dalit Consciousness"](/amaa/the-ideological-nature-of-the-emerging-dalit-consciousness/), where the composition is quoted.

**Source cited by the author:** *Vasalasutta*, verse 21 (footnote 17).

### Pambatti Cittar: Song on the Vedas, Knowledge and Caste Divisions {#pambatti-cittar-song}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
The four Vedas, Six kinds of Shastras,  
The many Tantras and Puranas,  
The Agamas which speak of the arts,  
And various kinds of other books  
Are of no use, just in vain.  
So dance Snake, dance!  

In a statue of stone changed with a chisel  
D'ya think there's understanding?  
D'ya think the idiots of the world  
Have any understanding?  
Will a flaw in a pan go away  
If you rule it with tamarind?  
Ignorance won't go away from the idiots  
So dance Snake, dance!  

We'll set fire to divisions of caste,  
We'll debate philosophical questions in the market place,  
We'll have dealing with despised households,  
We'll go around in different paths.
</div>

**Where it appears:** ["Dalits' Challenges to Religious Systems — A People Ignored by Church History"](/amaa/dalits-challenges-religious-systems/), under "The Cultural Expression of the Movement is Anti-Brahminism"; and ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(c), "They rejected the authority of the Vedas and other Brahmanical books"; and ["The Ideological Nature of the Emerging Dalit Consciousness"](/amaa/the-ideological-nature-of-the-emerging-dalit-consciousness/), where the composition is quoted.

**Source cited by the author:** Pambatti Cittar, quoted by K. Kailaspathy in "The Writings of the Tamil Siddhas", in Karine Schomer and W. H. McLeod (eds.), *The Santa – Studies in Devotional Tradition of India* (Delhi: Motilal Banarsidass, 1987), p. 390 (footnote 12).


#### Extract quoted in "Dalits' Challenges to Religious Systems — A People Ignored by Church History"

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
The Four Vedas, six kinds of Shastras,  
The many Tantras and Puranas,  
The Agamas which speak of the arts,  
And various kinds of other books  
Are of no use; just in vain  
So dance snake, dance!  

In a statue of stone whacked with a chisel  
D'ye think there's understanding?  
D'ye think the idiots of the world  
Have any understanding?  
Will a flaw in a pan go away  
If you rub it with tamarind?  
Ignorance won't go away from the idiots  
So dance snake, dance!  

We'll set fire to divisions of caste,  
We'll debate philosophical questions in the market place;  
We'll have dealings with despised households,  
We'll go around in different paths.
</div>

**Where it appears:** ["Dalits' Challenges to Religious Systems — A People Ignored by Church History"](/amaa/dalits-challenges-religious-systems/), under "The Cultural Expression of the Movement is Anti-Brahminism".

**Source cited by the author:** Pambatti Cittar, first two stanzas cited from David Buck, *Dance, Oh, Snake Dance*, pp. 107–109 (footnote 19); final stanza cited from *Cittar Gnanakkovai*, Pambatti Cittar, verse 123 (footnote 20).

### Sharankumar Limbale: "White Paper" {#sharankumar-limbale-white-paper}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
I ask for  
my rights as a man  
Each breath from my lungs  
set off a violent trembling  
in your texts and tradition  
your hell and heaven  
fearing pollution  
......  
I'll uproot the scripture like railway tracks.  
Burn like a city bus your lawless laws...
</div>

**Where it appears:** ["The Religious Factor in Dalit Liberation: Some Reflections"](/amaa/religious-factor-dalit-liberation/), in the Introduction, in the discussion of the scriptural roots of caste consciousness; and ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit Liberation Movement", where the opening lines are quoted again.

#### Extract quoted in "Dalits, Religions and Inter-faith Dialogue"

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
I ask for  
my rights as a man  
Each breath from my lungs  
sets off a violent trembling  
in your texts and traditions  
your hells and heavens  
fearing pollution  

I will uproot the scriptures like railway tracks  
Burn like a city bus your lawless laws.
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and the Traditional Hindu Heritage", section A, "The Stand of the Dalit Liberation Movement".

**Source cited by the author:** "White Paper" by Sharankumar Limbale, translated by Priya Adarkar, in *Poisoned Bread*, edited by Arjun Dangle (Bombay: Orient Longman, 1992), p. 64 (footnote 1).

**Source cited by the author:** Sharankumar Limbale, "White Paper", translated by Priya Adarkar, in *Poisoned Bread*, edited by Arjun Dangle, Orient Longman, Bombay, 1992, p. 64 (footnote 4).

**Online references checked:** The poem and its translation are reproduced in [Sabrang India's archive](https://sabrangindia.in/theme-info/india-at-60/). A version of the collection is also excerpted in [*The Dalit Brahmin and Other Stories*](https://dokumen.pub/the-dalit-brahmin-and-other-stories-1.html). The extract above preserves Ayrookuzhiel's wording and ellipsis; it is not the complete poem.




### Kapila: "The Brotherhood of Man" {#kapila-brotherhood-of-man}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Do rain and wind avoid  
some men among the rest  
Because their caste is low?  
When such men tread the earth  
Hast it quaked with rage?  
Or does the brilliant sun  
Refuse them its rays?  

Oh Brahmans, has our God  
E'er bid the teeming fields  
Bring forth the fruit and flowers  
For men of caste alone?  
Or made the forest green  
To gratify the eyes  
of none but Pariahs?  

Oh Brahmans, list to me!  
In all this blessed land  
There is but one great caste,  
One tribe and brotherhood  
One God doth dwell above,  
And he hath made us one  
In birth and frame and tongue.
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(a), "The essential unity of humankind and the oneness of God".

**Source cited by the author:** "The Brotherhood of Man", attributed to Kapila, in Charles E. Gover, *The Folk-Songs of Southern India*, translated and commented upon by Charles E. Gover (Madras: Higginbothams and Co., 1971), pp. 168–169 (footnote 7).

### Patira Kiriyar: "When shall our race be one great brotherhood" {#patira-kiriyar-brotherhood}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
When shall our race be one great brotherhood  
Unbroken by the tyranny of caste,  
which Kapila in early days withstood  
And taught that men were one in times now passed?
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(a).

**Source cited by the author:** Charles E. Gover, *The Folk-Songs of Southern India*, p. 159 (footnote 8). The essay attributes the lines to Patira Kiriyar.

### Vemana: "Why does thou again and again abuse a paraiar?" {#vemana-abuse-paraiar}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Why does thou again and again abuse a paraiar?  
Are not his blood and flesh and thine one?  
Of what caste is he who is inmingled with him?  
The deity animates his entire works.......  
They do not see that all castes are in fact one.
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(a).

**Source cited by the author:** C. P. Brown, *Verses of Vemana*, Asian Educational Services, 1986 (1829), pp. 210–215 (footnote 10).

### Telugu Folk Song on "Caste" {#telugu-folk-song-caste}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
If we look through all the earth  
Men, we see, have equal birth.  
Made in one great brotherhood,  
Equal in the sight of God.  
Food or caste or place of birth  
Cannot alter human worth  
Why let caste be so supreme?  
'Tis but folly's passing stream.  

While the iron age doth last,  
Men are good in every caste  
Blustering fools all men despise;  
None are good in such men's eyes.  
Viler than the meanest race  
Is the man before whose face  
Others only Sudras are.  
Hell for him shall ne'er unbar.  

Empty is the caste-dispute:  
All the castes have but one root  
Who on earth can ever decide  
Whom to praise and whom to deride?  
Why should we the pariah scorn,  
When his flesh and blood were born  
Like to ours? What caste is He  
Who doth dwell in all we see?
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(b), "They condemned caste in unequivocal terms".

**Source cited by the author:** "Telugu Folk Song on 'Caste'", in Charles E. Gover, *The Folk-Songs of Southern India*, p. 275 (footnote 11).


### Charles E. Gover: "Not in the smoke of sacrifice" {#gover-not-in-smoke-sacrifice}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Not in the smoke of sacrifice,  
Nor in the chant of Vedic hymns  
Does God look for the lowly mind  
That fitly enters into bliss  
The fiery God is found by those  
Who lust no more - who feel no pride -  
Whose sense close against sin and self-  
Who humbly walk before their God.
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(d), "Against Ritualism".

**Source cited by the author:** Charles E. Gover, *The Folk-Songs of Southern India*, p. 31 (footnote 16).

### Sivavakkiyar: Verses on Rituals and Temples {#sivavakkiyar-rituals-temples}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
The chanting of the four Vedas  
The meticulous study of the sacred scripts,  
The smearing of the holy ashes,  
And the muttering of prayers,  
Will not lead you to the Lord!  
Let your heart melt within you.  
And if you can be true to yourself  
Then you will join the limitless light  
and lead an endless life.  
You dumb fools performing the rituals  
with care and in leisureliness  
Do gods ever become stone?  
What can I do but laugh?  

Of what use are temples,  
And of what use are sacred tanks?  
Slavishly you gather to worship  
In temples and tanks.
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(d), "Against Ritualism".

**Source cited by the author:** Sivavakkiyar, as cited by K. Kailaspathy, "The Writings of the Tamil Siddhas", pp. 390–391 (footnote 17). The essay prints the name as "Civavakkiyar" in the note.

### "Thou art unclean! O touch me not!" {#thou-art-unclean}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
"Thou art unclean! O touch me not!"  
They cry. But who can draw the line?  
What man was born without a spot?  
In each man's flesh sin has a shrine.
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(f), "They denounced the idea of purity and pollution".

**Source cited by the author:** Charles E. Gover, *The Folk-Songs of Southern India*, p. 272 (footnote 18).

### Chokhamela: Verses on Purity and Impurity {#chokhamela-purity-impurity}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
All the five elements are equally impure  
The same impurity pervades the whole world!  
If that be so, what is it which may be called pure or impure?  
The body itself is the very source of filth!  
At the beginning and at the end, it is full of filth:  
Who is it then who could get pure? I do not know!  
Says Chokha, I myself wonder;  
How could anyone ever get rid of impurity?  

Who is pure, who is impure?  
My Vittal is beyond both!  
Who was ever polluted and by whom?  
He alone is totally pure, by His very nature!  
The impurity of all the five elements is present in all bodies:  
Who can ever be pure in this world?  
Says Chokha, my Vittal alone is pure.  
He the formless - yet standing on the brick!  

In impurity they were born, in impurity they died:  
Steeped in impurity, all of them passed away!  
While mourning others, they'll soon fall dead in their turn  
Yet, in their foolishness, they do not invoke the Name!  
How can they take pleasure in this body of theirs?  
In the end, it will remain bare.  
Says Chokha, do not put trust in your body  
At the end Yamas's noose will fall on your neck!
</div>

**Where it appears:** ["Dalits, Religions and Inter-faith Dialogue"](/amaa/dalits-religions-inter-faith-dialogue/), under "The Dalit and Inter-religious Dialogue", point 2(f).

**Source cited by the author:** "Chokhamela, an Untouchable Saint of Maharashtra", by Charlotte Vaudeville, in Gunther D. Sontheimer (ed.), *Bhakti in South Asian Regional Literatures* (Heidelberg: South Asia Institute, University of Heidelberg, 1981), p. 67 (footnote 20).


### L. S. Rokade: "To be or Not to be Born" {#ls-rokade-to-be-born}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
I spit on this great civilisation  
Is this land yours, mother  
because you were born here?  
Is it mine  
because I was born to you?  
Must I call this great land mine  
love it  
Sing its glory?  
Sorry, mother, but the truth to tell  
I must confess I wondered  
Should I be born  
Should I be born into this land.
</div>

**Where it appears:** ["The Religious Factor in Dalit Liberation: Some Reflections"](/amaa/religious-factor-dalit-liberation/), in the Introduction, in the discussion of anger in Dalit literature.

**Source cited by the author:** L. S. Rokade, "To be or Not to be Born", translated by Shanta Gokhale, in *Poisoned Bread*, edited by Arjun Dangle, Orient Longman, Bombay, 1992, pp. 1–2 (footnote 1).

**Online reference checked:** Shanta Gokhale discusses the poem and reproduces its opening and closing lines in ["Fire in the Belly"](https://shantagokhale.com/articles/features/10). The extract above follows Ayrookuzhiel's quotation, not the longer version available elsewhere.

### Baburao Bagul: "You who have made the mistake" {#baburao-bagul-made-mistake}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
What is an untouchable like? What does he look like?  
Does he look like the very image of leprosy?  
Or like the prophet's enemy  
Does he look like a heretic, a sinner, a profligate,  
or an atheist?  
Tell me,  
What will your answer be?  
Will you reply without hesitation:  
'Untouchable' - that's me?  
That's why I say -  
You who have made the mistake of being born in this country  
must now rectify it: either leave the country,  
or make war.
</div>

**Where it appears:** ["The Religious Factor in Dalit Liberation: Some Reflections"](/amaa/religious-factor-dalit-liberation/), in the Introduction, following the poem by L. S. Rokade.

**Source cited by the author:** Baburao Bagul, "You who have made the mistake", translated by Vilas Sarang, in *Poisoned Bread*, edited by Arjun Dangle, Orient Longman, Bombay, 1992, p. 70 (footnote 2).

**Online reference checked:** The poem and its translator are also identified in [Marathi Dalit Poetry in English Translation](https://marathidalitpoetry.blogspot.com/2014/07/you-who-have-made-mistakebaburao-bagul.html). The entry here preserves only the extract quoted by Ayrookuzhiel.


### Jyoti Lanjewar: "Caves" {#jyoti-lanjewar-caves}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
I have been silent all these days  
listening to the voice of right and wrong  
But now I will fan the flames  
for human rights.  
How did we ever get to this place  
this land which was never mother to us?  
Which never gave us even  
the life of cats and dogs  
I hold their unpardonable sins as witness  
and turn, here and now,  
a rebel.
</div>

**Where it appears:** ["The Religious Factor in Dalit Liberation: Some Reflections"](/amaa/religious-factor-dalit-liberation/), in the Introduction, after the discussion of Dalit revolt against traditional values.

**Source cited by the author:** Jyoti Lanjewar, "Caves", translated by Shanta Gokhale, in *Poisoned Bread*, edited by Arjun Dangle, Orient Longman, Bombay, 1992, p. 22 (footnote 6).

**Online references checked:** Shanta Gokhale's discussion of the poem appears in the [Goethe-Institut article "Poets translating Poets"](https://www.goethe.de/ins/in/lp/prj/ptp/mag/en15726454.htm). The poem is also reproduced in [Marathi Dalit Poetry in English Translation](https://marathidalitpoetry.blogspot.com/2014/07/cavesjyoti-lanjewar.html). Some online versions read "all these years"; this entry retains "all these days", as printed in Ayrookuzhiel's essay.

### Harish Bansode: Untitled Poem {#harish-bansode-untitled}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
We have begun a new life  
We have found our own temples  
Regained our lost faith  
All are equal here.
</div>

**Where it appears:** ["The Religious Factor in Dalit Liberation: Some Reflections"](/amaa/religious-factor-dalit-liberation/), in the section "Indigenous Religious Resources for anti-Caste Consciousness", in the discussion of contemporary Dalit poets.

**Source cited by the author:** The essay's footnote 9 attributes the quotation to "Harish Bonso de", quoted by Gangadhar Pantawane in "Evolving an Identity: The Development of a Dalit Culture", in *Untouchable: Voice of the Dalit Liberation Movement*, edited by Barbara Joshi, Select Book Service Syndicate, New Delhi, 1986, p. 85.

**Attribution note:** Ayrookuzhiel's footnote prints the name as "Harish Bonso de". Other references to this four-line poem identify the poet as Harish Bansode. See, for example, [Prakash Louis, "Regaining our lost faith"](https://www.india-seminar.com/2001/508/508%20prakash%20louis.htm) and the [IDSN report](https://idsn.org/wp-content/uploads/user_folder/pdf/New_files/Other_documents/LENNOX_C_FINAL_Nov_2009.pdf). The heading uses the more widely attested spelling, while the original footnote spelling is recorded here.



### Punthanam: Verse on the Rise and Fall of Human Fortune {#punthanam-rise-and-fall}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
Randu nalu dinamkondu oruttane tandilletti nadattunnatum Bhavan,  
Malika mukaliker iya mannante tolil marapu kettunatum Bhavan.

(Within just two or four days, You have a man carried on a bier;  
You place a burden on the shoulders of a king who has risen to the heights of his palace.)
</div>

**Where it appears:** ["The Living Hindu Popular Religious Consciousness and Some Reflections on It in the Context of Hindu-Christian Dialogue"](/amaa/living-hindu-popular-religious-consciousness/), section I.B. (2), in the discussion of how awareness of human vulnerability leads people to affirm religious faith.

**Attribution and translation:** Ayrookuzhiel introduces the lines as a quotation from Punthanam. The essay's note 1 states that the English translation was not included in the original journal publication and was added for the present publication. No further bibliographic details for the quoted verse are supplied in the essay.




### Unidentified Dalit Poet: "O heirs of Manu" {#unidentified-dalit-poet-heirs-of-manu}

**As quoted by A. M. A. Ayrookuzhiel**

<div class="poem" markdown="1">
O heirs of Manu  
For millennia we have watched  
Our own naked evening  
In half a dozen huts on the village boundary.  
Our countless bodies have been burning  
Set afire by your feeble thoughts.
</div>

**Where it appears:** ["Dalit Theology: A Movement of Counter-Culture"](/amaa/dalit-theology-movement-counter-culture-full-text/), in the discussion of Dalit poetry and the rejection of Brahmanical culture.

**Source cited by the author:** A Dalit poet, quoted in Barbara R. Joshi, *Untouchable: Voice of the Dalit Liberation Movement* (Select Book Service Syndicate, New Delhi, 1986), p. 83 (footnote 24). The poet is not identified in the essay.

<!-- ALL ENTRIES AND TEXT ABOVE THIS LINE -->
{% include navbox-amaa.html %}
