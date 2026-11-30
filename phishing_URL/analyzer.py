from urllib.parse import urlparse
import re


class URLAnalyzer:
    """
    URLAnalyzer analyzes a URL using different security indicators.

    The analyzer does NOT prove that a URL is malicious.
    It calculates a rule-based risk score based on
    characteristics commonly associated with suspicious URLs.
    """
    def __init__(self, url):
        # Private variables are used here to demonstrate
        self.__url = url
        self.__score = 0
        self.__reasons = []

    def check_https(self):
        """
        Checks whether the URL uses HTTPS.

        HTTPS is only one security indicator.
        Using HTTPS does NOT guarantee that a website is legitimate.
        """

        if self.__url.lower().startswith("https://"):
            return True

        self.__score += 10
        self.__reasons.append("URL does not use HTTPS")
        return False

    def check_url_length(self):
        """
        Checks whether the URL is unusually long.

        URL length alone does not indicate phishing.
        It is treated as one heuristic among several.
        """

        if len(self.__url) > 75:
            self.__score += 10
            self.__reasons.append("URL is unusually long")
            return True

        return False

    def check_ip_address(self):
        """
        Checks whether the hostname appears to be an IPv4 address.

        An IP address in a URL can be a risk indicator,
        but it does not automatically mean the URL is malicious.
        """
        parsed_url = urlparse(self.__url)
        hostname = parsed_url.hostname

        if hostname is None:
            return False

        pattern = r"^\d{1,3}(\.\d{1,3}){3}$"

        if re.match(pattern, hostname):
            self.__score += 20
            self.__reasons.append("URL uses an IP address instead of a domain")
            return True

        return False

    def check_suspicious_keywords(self):
        """
        Searches for predefined words that are commonly found
        in suspicious or deceptive URLs.

        A list is used to store the keywords.
        """

        suspicious_keywords = [
            "login",
            "signin",
            "verify",
            "verification",
            "account",
            "password",
            "secure",
            "update",
            "confirm",
            "bank"
        ]

        found_keywords = []
        # The for loop checks every keyword against the URL.
        for keyword in suspicious_keywords:
            if keyword in self.__url.lower():
                found_keywords.append(keyword)

        if found_keywords:
            self.__score += min(len(found_keywords) * 10, 30)
            self.__reasons.append(
                "Suspicious keywords found: " +
                ", ".join(found_keywords)
            )
            return found_keywords

        return found_keywords

    def check_special_characters(self):
        """
        Checks for certain unusual characters.

        A set is used because a set stores unique values.
        """

        special_characters = {"@", "%", "_"}

        found_characters = set()

        for character in special_characters:
            if character in self.__url:
                found_characters.add(character)

        if found_characters:
            self.__score += 10
            self.__reasons.append(
                "Unusual characters found: " +
                ", ".join(found_characters)
            )
            return found_characters

        return found_characters

    def classify(self):
        """
        Converts the numerical risk score into a category.
        """

        if self.__score >= 60:
            return "HIGH RISK"
        elif self.__score >= 30:
            return "SUSPICIOUS"
        else:
            return "SAFE"

    def analyze(self):
        """
        Runs all URL checks and returns the final analysis.

        A tuple is used to return the main results together.
        """

        # Reset values so analyze() can safely be called again.
        self.__score = 0
        self.__reasons = []

        self.check_https()
        self.check_url_length()
        self.check_ip_address()
        self.check_suspicious_keywords()
        self.check_special_characters()

        classification = self.classify()

        # Tuple: fixed collection of analysis results.
        result = (
            self.__url,
            self.__score,
            classification,
            self.__reasons
        )

        return result