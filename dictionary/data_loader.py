"""
Sample data loader for populating the dictionary with initial words.
"""

from .dictionary import OfflineDictionary


def load_sample_data(dictionary: OfflineDictionary):
    """
    Load sample dictionary data.

    Args:
        dictionary: OfflineDictionary instance
    """
    sample_words = [
        {
            'word': 'serendipity',
            'definition': 'The occurrence and development of events by chance in a happy or beneficial way.',
            'pronunciation': 'ser-uhn-DIP-i-tee',
            'part_of_speech': 'noun',
            'example': 'A fortunate stroke of serendipity brought the two old friends together after years apart.',
            'etymology': 'Coined by Horace Walpole in 1754, from the Persian fairy tale "The Three Princes of Serendip"',
            'synonyms': ['chance', 'fortune', 'luck', 'fate'],
            'antonyms': ['misfortune', 'bad luck', 'design', 'plan']
        },
        {
            'word': 'ephemeral',
            'definition': 'Lasting for a very short time; transitory.',
            'pronunciation': 'ih-FEM-er-uhl',
            'part_of_speech': 'adjective',
            'example': 'The beauty of cherry blossoms is ephemeral, lasting only a few weeks each spring.',
            'etymology': 'From Greek ephemeros "lasting only a day"',
            'synonyms': ['fleeting', 'transient', 'temporary', 'brief', 'momentary'],
            'antonyms': ['permanent', 'eternal', 'everlasting', 'enduring']
        },
        {
            'word': 'eloquent',
            'definition': 'Fluent or persuasive in speaking or writing; clearly expressing or indicating something.',
            'pronunciation': 'EL-uh-kwuhnt',
            'part_of_speech': 'adjective',
            'example': 'Her eloquent speech moved the audience to tears.',
            'etymology': 'From Latin eloquens, from eloqui "to speak out"',
            'synonyms': ['articulate', 'fluent', 'persuasive', 'expressive'],
            'antonyms': ['inarticulate', 'ineloquent', 'tongue-tied']
        },
        {
            'word': 'resilient',
            'definition': 'Able to withstand or recover quickly from difficult conditions; adaptable.',
            'pronunciation': 'rih-ZIL-yuhnt',
            'part_of_speech': 'adjective',
            'example': 'Despite facing many challenges, she remained resilient and optimistic.',
            'etymology': 'From Latin resilire "to rebound, recoil"',
            'synonyms': ['tough', 'strong', 'hardy', 'robust', 'adaptable'],
            'antonyms': ['weak', 'fragile', 'brittle', 'vulnerable']
        },
        {
            'word': 'ubiquitous',
            'definition': 'Present, appearing, or found everywhere; omnipresent.',
            'pronunciation': 'yoo-BIK-wi-tuhs',
            'part_of_speech': 'adjective',
            'example': 'Smartphones have become ubiquitous in modern society.',
            'etymology': 'From Latin ubique "everywhere"',
            'synonyms': ['omnipresent', 'pervasive', 'universal', 'everywhere'],
            'antonyms': ['rare', 'scarce', 'uncommon', 'limited']
        },
        {
            'word': 'paradigm',
            'definition': 'A typical example or pattern of something; a model. In science, a worldview underlying theories.',
            'pronunciation': 'PAIR-uh-dime',
            'part_of_speech': 'noun',
            'example': 'The discovery led to a paradigm shift in our understanding of the universe.',
            'etymology': 'From Greek paradeigma "pattern, model"',
            'synonyms': ['model', 'pattern', 'example', 'standard', 'archetype'],
            'antonyms': ['anomaly', 'exception', 'deviation']
        },
        {
            'word': 'ameliorate',
            'definition': 'To make something bad or unsatisfactory better; improve.',
            'pronunciation': 'uh-MEEL-yuh-rayt',
            'part_of_speech': 'verb',
            'example': 'The government introduced policies to ameliorate the housing crisis.',
            'etymology': 'From Latin melior "better"',
            'synonyms': ['improve', 'enhance', 'better', 'upgrade', 'reform'],
            'antonyms': ['worsen', 'deteriorate', 'decline', 'degrade']
        },
        {
            'word': 'cacophony',
            'definition': 'A harsh, discordant mixture of sounds.',
            'pronunciation': 'kuh-KAH-fuh-nee',
            'part_of_speech': 'noun',
            'example': 'The cacophony of car horns and construction noise made it hard to concentrate.',
            'etymology': 'From Greek kakophonia, from kakos "bad" + phone "sound"',
            'synonyms': ['discord', 'dissonance', 'noise', 'din'],
            'antonyms': ['harmony', 'melody', 'euphony', 'symphony']
        },
        {
            'word': 'benevolent',
            'definition': 'Well meaning and kindly; serving a charitable rather than profit-making purpose.',
            'pronunciation': 'buh-NEV-uh-luhnt',
            'part_of_speech': 'adjective',
            'example': 'The benevolent donor funded scholarships for underprivileged students.',
            'etymology': 'From Latin bene "well" + volent- "wishing"',
            'synonyms': ['kind', 'compassionate', 'generous', 'charitable', 'altruistic'],
            'antonyms': ['malevolent', 'cruel', 'unkind', 'malicious']
        },
        {
            'word': 'meticulous',
            'definition': 'Showing great attention to detail; very careful and precise.',
            'pronunciation': 'muh-TIK-yuh-luhs',
            'part_of_speech': 'adjective',
            'example': 'The scientist kept meticulous records of every experiment.',
            'etymology': 'From Latin meticulosus "fearful"',
            'synonyms': ['careful', 'thorough', 'precise', 'scrupulous', 'fastidious'],
            'antonyms': ['careless', 'sloppy', 'negligent', 'haphazard']
        },
        {
            'word': 'pragmatic',
            'definition': 'Dealing with things sensibly and realistically in a way based on practical considerations.',
            'pronunciation': 'prag-MAT-ik',
            'part_of_speech': 'adjective',
            'example': 'She took a pragmatic approach to solving the budget problem.',
            'etymology': 'From Greek pragma "deed, act"',
            'synonyms': ['practical', 'realistic', 'sensible', 'down-to-earth'],
            'antonyms': ['impractical', 'idealistic', 'unrealistic', 'theoretical']
        },
        {
            'word': 'zealous',
            'definition': 'Having or showing great energy or enthusiasm in pursuit of a cause or objective.',
            'pronunciation': 'ZEL-uhs',
            'part_of_speech': 'adjective',
            'example': 'She was a zealous advocate for environmental protection.',
            'etymology': 'From Greek zelos "zeal, ardor, eagerness"',
            'synonyms': ['enthusiastic', 'fervent', 'passionate', 'ardent', 'devoted'],
            'antonyms': ['apathetic', 'indifferent', 'unenthusiastic', 'lukewarm']
        },
        {
            'word': 'verbose',
            'definition': 'Using or expressed in more words than are needed; wordy.',
            'pronunciation': 'ver-BOHS',
            'part_of_speech': 'adjective',
            'example': 'His verbose writing style made the report difficult to read.',
            'etymology': 'From Latin verbosus, from verbum "word"',
            'synonyms': ['wordy', 'long-winded', 'prolix', 'rambling'],
            'antonyms': ['concise', 'brief', 'succinct', 'terse', 'laconic']
        },
        {
            'word': 'quintessential',
            'definition': 'Representing the most perfect or typical example of a quality or class.',
            'pronunciation': 'kwin-tuh-SEN-shuhl',
            'part_of_speech': 'adjective',
            'example': 'He is the quintessential gentleman, always polite and considerate.',
            'etymology': 'From Latin quinta essentia "fifth essence"',
            'synonyms': ['typical', 'archetypal', 'classic', 'definitive', 'ideal'],
            'antonyms': ['atypical', 'abnormal', 'unusual', 'unconventional']
        },
        {
            'word': 'profound',
            'definition': 'Very great or intense; having or showing deep insight or understanding.',
            'pronunciation': 'pruh-FOUND',
            'part_of_speech': 'adjective',
            'example': 'The book had a profound impact on my worldview.',
            'etymology': 'From Latin profundus "deep, vast"',
            'synonyms': ['deep', 'intense', 'extreme', 'thoughtful', 'philosophical'],
            'antonyms': ['shallow', 'superficial', 'trivial', 'slight']
        },
        {
            'word': 'ambiguous',
            'definition': 'Open to more than one interpretation; having a double meaning; unclear or inexact.',
            'pronunciation': 'am-BIG-yoo-uhs',
            'part_of_speech': 'adjective',
            'example': 'The politician gave an ambiguous answer to avoid controversy.',
            'etymology': 'From Latin ambiguus "having double meaning"',
            'synonyms': ['unclear', 'vague', 'equivocal', 'cryptic', 'puzzling'],
            'antonyms': ['clear', 'unambiguous', 'explicit', 'definite']
        },
        {
            'word': 'tenacious',
            'definition': 'Tending to keep a firm hold of something; persistent in maintaining a position or opinion.',
            'pronunciation': 'tuh-NAY-shuhs',
            'part_of_speech': 'adjective',
            'example': 'Her tenacious determination helped her overcome every obstacle.',
            'etymology': 'From Latin tenax "holding fast"',
            'synonyms': ['persistent', 'determined', 'resolute', 'steadfast', 'dogged'],
            'antonyms': ['yielding', 'weak', 'irresolute', 'hesitant']
        },
        {
            'word': 'lucid',
            'definition': 'Expressed clearly; easy to understand; showing the ability to think clearly.',
            'pronunciation': 'LOO-sid',
            'part_of_speech': 'adjective',
            'example': 'Despite her age, she remained lucid and articulate.',
            'etymology': 'From Latin lucidus "light, clear"',
            'synonyms': ['clear', 'coherent', 'intelligible', 'comprehensible'],
            'antonyms': ['confused', 'unclear', 'muddled', 'obscure']
        },
        {
            'word': 'innovative',
            'definition': 'Featuring new methods; advanced and original; introducing new ideas.',
            'pronunciation': 'IN-uh-vay-tiv',
            'part_of_speech': 'adjective',
            'example': 'The company is known for its innovative approach to technology.',
            'etymology': 'From Latin innovare "to renew, restore"',
            'synonyms': ['creative', 'original', 'inventive', 'novel', 'groundbreaking'],
            'antonyms': ['traditional', 'conventional', 'unoriginal', 'derivative']
        },
        {
            'word': 'cognitive',
            'definition': 'Related to the mental processes of perception, memory, judgment, and reasoning.',
            'pronunciation': 'KOG-ni-tiv',
            'part_of_speech': 'adjective',
            'example': 'Regular exercise can improve cognitive function in older adults.',
            'etymology': 'From Latin cognoscere "to get to know"',
            'synonyms': ['mental', 'intellectual', 'cerebral', 'rational'],
            'antonyms': ['physical', 'emotional', 'instinctive']
        }
    ]

    print("Loading sample dictionary data...")
    loaded_count = 0

    for word_data in sample_words:
        try:
            word = word_data.pop('word')
            synonyms = word_data.pop('synonyms', None)
            antonyms = word_data.pop('antonyms', None)

            dictionary.add_word(
                word=word,
                synonyms=synonyms,
                antonyms=antonyms,
                **word_data
            )
            loaded_count += 1
            print(f"  Loaded: {word}")
        except Exception as e:
            print(f"  Error loading '{word}': {e}")

    print(f"\nSuccessfully loaded {loaded_count} words into the dictionary!")
    return loaded_count
