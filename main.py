import nltk
import heapq
import string

def summarize_legal_document(document, num_sentences=3):
    """
    Summarizes a legal document using nltk.

    Args:
        document (str): The legal document to summarize.
        num_sentences (int): The number of sentences in the summary.

    Returns:
        str: The summary of the legal document.
    """

    # Tokenize the document into sentences
    try:
        sentences = nltk.sent_tokenize(document)
    except LookupError:
        nltk.download('punkt')
        sentences = nltk.sent_tokenize(document)

    # Remove punctuation and convert to lowercase
    formatted_sentences = [sentence.translate(str.maketrans('', '', string.punctuation)).lower() for sentence in sentences]

    # Tokenize the sentences into words
    try:
        stop_words = nltk.corpus.stopwords.words('english')
    except LookupError:
        nltk.download('stopwords')
        stop_words = nltk.corpus.stopwords.words('english')

    word_frequencies = {}
    for sentence in formatted_sentences:
        words = nltk.word_tokenize(sentence)
        for word in words:
            if word not in stop_words:
                if word not in word_frequencies.keys():
                    word_frequencies[word] = 1
                else:
                    word_frequencies[word] += 1

    # Calculate the weighted frequency of each word
    maximum_frequency = max(word_frequencies.values())
    for word in word_frequencies.keys():
        word_frequencies[word] = (word_frequencies[word] / maximum_frequency)

    # Calculate the sentence scores
    sentence_scores = {}
    for sentence in sentences:
        for word in nltk.word_tokenize(sentence.translate(str.maketrans('', '', string.punctuation)).lower()):
            if word in word_frequencies.keys():
                if len(sentence.split(' ')) < 30: # Limit sentence length to avoid excessively long sentences
                    if sentence not in sentence_scores.keys():
                        sentence_scores[sentence] = word_frequencies[word]
                    else:
                        sentence_scores[sentence] += word_frequencies[word]

    # Get the best sentences
    best_sentences = heapq.nlargest(num_sentences, sentence_scores, key=sentence_scores.get)

    # Return the summary
    summary = ' '.join(best_sentences)
    return summary

if __name__ == '__main__':
    # Sample legal document (replace with your actual document)
    legal_document = """
    This is a sample legal document. It is intended for demonstration purposes only.
    The purpose of this document is to illustrate the functionality of the text summarization tool.
    This document outlines the terms and conditions of a hypothetical agreement.
    The agreement is between two parties, Party A and Party B.
    Party A agrees to provide services to Party B.
    Party B agrees to pay Party A for the services rendered.
    The payment terms are as follows: $100 per hour.
    This agreement is governed by the laws of the State of California.
    Any disputes arising from this agreement shall be resolved through arbitration.
    This document is confidential and should not be disclosed to third parties.
    """

    # Generate the summary
    summary = summarize_legal_document(legal_document)

    # Print the summary
    print("Summary:")
    print(summary)