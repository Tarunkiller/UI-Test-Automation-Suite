import pytest
from pages.search_page import SearchPage
from test_data.test_data import TestData

@pytest.mark.smoke
@pytest.mark.regression
def test_valid_search_query(driver, base_urls):
    """Verify standard search delivers results with the queried term."""
    search_page = SearchPage(driver)
    search_page.open_url(base_urls["base_url_search"])
    
    search_page.search_for(TestData.VALID_SEARCH_QUERY)
    
    # Assert current URL or title has the query
    assert TestData.VALID_SEARCH_QUERY in driver.title or TestData.VALID_SEARCH_QUERY in search_page.get_page_heading(), \
        f"Search query '{TestData.VALID_SEARCH_QUERY}' should be displayed in the target heading or page title"

@pytest.mark.regression
def test_invalid_search_query(driver, base_urls):
    """Verify search for random terms handles gracefully and doesn't redirect to an article."""
    search_page = SearchPage(driver)
    search_page.open_url(base_urls["base_url_search"])
    
    search_page.search_for(TestData.INVALID_SEARCH_QUERY)
    
    # Expect heading not matching a specific query OR matching "Search results"
    heading = search_page.get_page_heading()
    assert "Search results" in heading or "No results" in heading or "Search" in heading, \
        f"Expected search results or fallback heading instead of a specific article. Actual heading: {heading}"
