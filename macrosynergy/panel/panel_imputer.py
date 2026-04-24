from typing import List
import warnings

import pandas as pd
from datetime import datetime

from macrosynergy.management.types.qdf.classes import QuantamentalDataFrame
from macrosynergy.management.utils.df_utils import reduce_df


class BasePanelImputer:
    """
    Base class for imputing missing values in a panel DataFrame. Defines an overall
    structure for how the imputation should be performed, without the imputation method.
    Separate subclasses should be created for each imputation method, which will have a
    defined impute technique.

    Parameters
    ----------
    df : ~pandas.DataFrame
        DataFrame containing the panel data.
    xcats : List[str]
        List of extended categories.
    cids : List[str]
        List of cross sections.
    start : str
        Start date in ISO format.
    end : str
        End date in ISO format.
    min_cids : int
        Minimum number of cross sections required to perform imputation on a specific
        real date. Default is len(cids) // 2.
    postfix : str
        Postfix to add to the extended categories after imputation. Default is "F".
    """

    def __init__(
        self,
        df: pd.DataFrame,
        xcats: List[str],
        cids: List[str],
        start: str = None,
        end: str = None,
        min_cids: int = None,
        postfix: str = "F",
    ):
        if not isinstance(df, pd.DataFrame):
            raise TypeError("df must be a pandas DataFrame")
        else:
            df = QuantamentalDataFrame(df)
        if not isinstance(xcats, list):
            raise TypeError("xcats must be a list")
        if not isinstance(cids, list):
            raise TypeError("cids must be a list")
        if start is None:
            start = df["real_date"].min().strftime("%Y-%m-%d")
        if not isinstance(start, str):
            raise TypeError("start must be a string")
        else:
            try:
                start = datetime.strptime(start, "%Y-%m-%d")
            except ValueError:
                raise ValueError("start must be in the format 'YYYY-MM-DD'")
        if end is None:
            end = df["real_date"].max().strftime("%Y-%m-%d")
        if not isinstance(end, str):
            raise TypeError("end must be a string")
        else:
            try:
                end = datetime.strptime(end, "%Y-%m-%d")
            except ValueError:
                raise ValueError("end must be in the format 'YYYY-MM-DD'")
        if min_cids is None:
            min_cids = len(cids) // 2
        elif not isinstance(min_cids, int) or min_cids < 0:
            raise TypeError("min_cids must be a non-negative integer")
        if not isinstance(postfix, str):
            raise TypeError("postfix must be a string")

        if min_cids > df["cid"].nunique():
            raise ValueError(
                "min_cids must be less than or equal to the number of unique cids in df"
            )

        self.cids = cids
        self.xcats = xcats
        self.start = start
        self.end = end
        self.min_cids = min_cids
        self.postfix = postfix
        self.imputed = False
        self.blacklist = {xcat: {} for xcat in xcats}

        self.df = QuantamentalDataFrame(
            reduce_df(df, xcats=xcats, start=self.start, end=self.end).dropna()
        )
        self._as_categorical = df.InitializedAsCategorical

    def impute(self):
        """
        Returns the imputed DataFrame.
        """
        pass

    def get_impute_function(self, group):
        """
        Abstract method that should be implemented in a subclass. Defines the imputation
        technique to be used on a group of values.
        """
        raise NotImplementedError(
            "get_impute_function must be implemented in a subclass"
        )

    def generate_blacklist(self, diff: pd.DataFrame):
        """
        Generates a dictionary of cross sections and dates that have been imputed in the
        same format as a blacklist dictionary. For each cross section it stores a date
        range where imputation has been performed.

        Parameters
        ----------
        diff : ~pandas.DataFrame
            DataFrame containing the differences between the original and imputed
            DataFrames.
        """
        pass

    def return_blacklist(self, xcat: str = None):
        pass


class MeanPanelImputer(BasePanelImputer):
    """
    Imputer class that fills missing values with the global cross-sectional mean.
    If the group has less than min_cids non-missing values, the group is left as is.
    """

    def get_impute_function(self, group):
        pass


class MedianPanelImputer(BasePanelImputer):
    """
    Imputer class that fills missing values with the global cross-sectional median.
    If the group has less than min_cids non-missing values, the group is left as is.
    """

    def get_impute_function(self, group):
        pass
