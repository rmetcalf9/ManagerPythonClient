import PythonAPIClientBase
import copy
import json
# This is the V4 client
#  it is designed to work always with the same business
#  only for local so no login

class ManagerClientV4(PythonAPIClientBase.APIClientBase):
    def __init__(self, baseUrl, business_name, mock=None, forceOneRequestAtATime=False, verboseLogging=PythonAPIClientBase.VerboseLoggingNullLogClass(), debug=False):
        self.debug = debug
        self.business_name = business_name
        useBaseUrl = baseUrl
        if useBaseUrl != "MOCK":
            if not baseUrl.endswith("/api4"):
                raise Exception(f"Baseurl does not have a /api4 endpoint {baseUrl} (Do you need Client?")
            useBaseUrl = useBaseUrl
        super().__init__(baseURL=useBaseUrl, mock=mock, forceOneRequestAtATime=forceOneRequestAtATime, verboseLogging=verboseLogging)

    def sendRequest(self, reqFn, url, loginSession, data, origin, injectHeadersFn, postRefreshCall=False, skipLockCheck=False, params=None):
        business_params = {}
        if params is not None:
            business_params = copy.deepcopy(params)
        business_params["business"] = self.business_name
        return super().sendRequest(reqFn, url, loginSession, data, origin, injectHeadersFn, postRefreshCall, skipLockCheck, params=business_params)

    def get_profit_and_loss_statement_batch(self):
        apiPath = "/profit-and-loss-statement-batch"
        response = self.sendGetRequest(
            url=apiPath,
            loginSession=None
        )
        if response.status_code != 200:
            raise Exception(f"Error getting {apiPath} ({response.status_code} - {response.text})")
        data = json.loads(response.text)
        return data

    def get_profit_and_loss_statement_view(self, key):
        apiPath = "/profit-and-loss-statement-view"
        params = {
            "key": key
        }
        response = self.sendGetRequest(
            url=apiPath,
            loginSession=None,
            params=params
        )
        if response.status_code != 200:
            raise Exception(f"Error getting {apiPath} ({response.status_code} - {response.text})")
        data = json.loads(response.text)
        return data


    def get_balance_sheet_batch(self):
        apiPath = "/balance-sheet-batch"
        response = self.sendGetRequest(
            url=apiPath,
            loginSession=None
        )
        if response.status_code != 200:
            raise Exception(f"Error getting {apiPath} ({response.status_code} - {response.text})")
        data = json.loads(response.text)
        return data

    def get_balance_sheet_view(self, key):
        apiPath = "/balance-sheet-view"
        params = {
            "key": key
        }
        response = self.sendGetRequest(
            url=apiPath,
            loginSession=None,
            params=params
        )
        if response.status_code != 200:
            raise Exception(f"Error getting {apiPath} ({response.status_code} - {response.text})")
        data = json.loads(response.text)
        return data

    def get_trial_balance_batch(self):
        apiPath = "/trial-balance-batch"
        response = self.sendGetRequest(
            url=apiPath,
            loginSession=None
        )
        if response.status_code != 200:
            raise Exception(f"Error getting {apiPath} ({response.status_code} - {response.text})")
        data = json.loads(response.text)
        return data

    def get_trial_balance_view(self, key):
        apiPath = "/trial-balance-view"
        params = {
            "key": key
        }
        response = self.sendGetRequest(
            url=apiPath,
            loginSession=None,
            params=params
        )
        if response.status_code != 200:
            raise Exception(f"Error getting {apiPath} ({response.status_code} - {response.text})")
        data = json.loads(response.text)
        return data

    def create_profit_and_loss_statement(
        self,
        from_date,
        to_date,
        title,
        description,
        accounting_method=0,
        footer=None,
        account_codes=False,
        exclude_zero_balances=True,
        column_name=None,
        division=None
    ):
        apiPath = "/profit-and-loss-statement"

        payload = {
            "business": self.business_name,
            "value": {
                "title": title,
                "description": description,
                "periods": [
                    {
                        "fromDate": from_date,
                        "toDate": to_date,
                        "division": division,
                        "columnName": column_name
                    }
                ],
                "accountingMethod": accounting_method,
                "footer": footer,
                "accountCodes": account_codes,
                "excludeZeroBalances": exclude_zero_balances
            }
        }

        def injectHeadersFn(headers):
            headers["Content-Type"] = "application/json"

        response = self.sendPostRequest(
            url=apiPath,
            loginSession=None,
            data=json.dumps(payload),
            injectHeadersFn=injectHeadersFn
        )

        if response.status_code != 200:
            raise Exception(
                f"Error creating {apiPath} "
                f"({response.status_code} - {response.text})"
            )

        return json.loads(response.text)

    def update_profit_and_loss_statement(
        self,
        key,
        periods,  # [from_date, to_date, column_name, division]
        title,
        description,
        accounting_method=0,
        footer=None,
        account_codes=False,
        exclude_zero_balances=True,
        rounding=0,
        groups_to_collapse=None
    ):
        apiPath = "/profit-and-loss-statement"
        if not isinstance(periods, list) or not all(isinstance(period, dict) for period in periods):
            raise ValueError("periods must be a list of dict")

        payload = {
            "business": self.business_name,
            "key": key,
            "value": {
                "title": title,
                "description": description,
                "periods": [
                    {
                        "fromDate": period["fromDate"],
                        "toDate": period["toDate"],
                        "division": period.get("division"),
                        "columnName": period.get("columnName")
                    }
                    for period in periods
                ],
                "accountingMethod": accounting_method,
                "footer": footer,
                "accountCodes": account_codes,
                "excludeZeroBalances": exclude_zero_balances,
                "rounding": rounding,
                "groupsToCollapse": groups_to_collapse
            }
        }

        def injectHeadersFn(headers):
            headers["Content-Type"] = "application/json"

        response = self.sendPutRequest(
            url=apiPath,
            loginSession=None,
            data=json.dumps(payload),
            injectHeadersFn=injectHeadersFn
        )

        if response.status_code != 200:
            raise Exception(
                f"Error updating {apiPath} "
                f"({response.status_code} - {response.text})"
            )

        return json.loads(response.text)

    def create_balance_sheet(
        self,
        periods,
        title,
        description,
        accounting_method=0,
        footer=None,
        account_codes=False,
        exclude_zero_balances=True,
        rounding=0,
        layout=0,
        groups_to_collapse=None,
        custom_theme=False,
        custom_theme_id=None
    ):
        apiPath = "/balance-sheet"

        payload = {
            "business": self.business_name,
            "value": {
                "title": title,
                "description": description,
                "periods": [
                    {
                        "date": date,
                        "division": division,
                        "columnName": column_name
                    }
                    for date, division, column_name in periods
                ],
                "accountingMethod": accounting_method,
                "rounding": rounding,
                "layout": layout,
                "groupsToCollapse": groups_to_collapse,
                "footer": footer,
                "accountCodes": account_codes,
                "excludeZeroBalances": exclude_zero_balances,
                "customTheme": custom_theme,
                "customThemeId": custom_theme_id
            }
        }

        def injectHeadersFn(headers):
            headers["Content-Type"] = "application/json"

        response = self.sendPostRequest(
            url=apiPath,
            loginSession=None,
            data=json.dumps(payload),
            injectHeadersFn=injectHeadersFn
        )

        if response.status_code != 200:
            raise Exception(
                f"Error creating {apiPath} "
                f"({response.status_code} - {response.text})"
            )

        return json.loads(response.text)

    def update_balance_sheet(
        self,
        key,
        periods,
        title,
        description,
        accounting_method=0,
        footer=None,
        account_codes=False,
        exclude_zero_balances=True,
        rounding=0,
        layout=0,
        groups_to_collapse=None,
        custom_theme=False,
        custom_theme_id=None
    ):
        apiPath = "/balance-sheet"
        if not isinstance(periods, list) or not all(isinstance(period, dict) for period in periods):
            raise ValueError("periods must be a list of dict")

        payload = {
            "business": self.business_name,
            "key": key,
            "value": {
                "title": title,
                "description": description,
                "periods": [
                    {
                        "date": period.get("date"),
                        "division": period.get("division"),
                        "columnName": period.get("columnName")
                    }
                    for period in periods
                ],
                "accountingMethod": accounting_method,
                "rounding": rounding,
                "layout": layout,
                "groupsToCollapse": groups_to_collapse,
                "footer": footer,
                "accountCodes": account_codes,
                "excludeZeroBalances": exclude_zero_balances,
                "customTheme": custom_theme,
                "customThemeId": custom_theme_id
            }
        }

        def injectHeadersFn(headers):
            headers["Content-Type"] = "application/json"

        response = self.sendPutRequest(
            url=apiPath,
            loginSession=None,
            data=json.dumps(payload),
            injectHeadersFn=injectHeadersFn
        )

        if response.status_code != 200:
            raise Exception(
                f"Error updating {apiPath} "
                f"({response.status_code} - {response.text})"
            )

        return json.loads(response.text)

    def create_trial_balance(
        self,
        periods,
        title,
        description,
        accounting_method=0,
        account_codes=False,
        exclude_zero_balances=False,
        custom_theme=False,
        custom_theme_id=None
    ):
        apiPath = "/trial-balance"

        payload = {
            "business": self.business_name,
            "value": {
                "title": title,
                "description": description,
                "periods": [
                    {
                        "fromDate": from_date,
                        "toDate": to_date,
                        "division": division,
                        "columnName": column_name
                    }
                    for from_date, to_date, division, column_name in periods
                ],
                "accountingMethod": accounting_method,
                "accountCodes": account_codes,
                "excludeZeroBalances": exclude_zero_balances,
                "customTheme": custom_theme,
                "customThemeId": custom_theme_id
            }
        }

        def injectHeadersFn(headers):
            headers["Content-Type"] = "application/json"

        response = self.sendPostRequest(
            url=apiPath,
            loginSession=None,
            data=json.dumps(payload),
            injectHeadersFn=injectHeadersFn
        )

        if response.status_code != 200:
            raise Exception(
                f"Error creating {apiPath} "
                f"({response.status_code} - {response.text})"
            )

        return json.loads(response.text)

    def update_trial_balance(
        self,
        key,
        periods,
        title,
        description,
        accounting_method=0,
        account_codes=False,
        exclude_zero_balances=False,
        custom_theme=False,
        custom_theme_id=None
    ):
        apiPath = "/trial-balance"

        payload = {
            "business": self.business_name,
            "key": key,
            "value": {
                "title": title,
                "description": description,
                "periods": [
                    {
                        "fromDate": from_date,
                        "toDate": to_date,
                        "division": division,
                        "columnName": column_name
                    }
                    for from_date, to_date, division, column_name in periods
                ],
                "accountingMethod": accounting_method,
                "accountCodes": account_codes,
                "excludeZeroBalances": exclude_zero_balances,
                "customTheme": custom_theme,
                "customThemeId": custom_theme_id
            }
        }

        def injectHeadersFn(headers):
            headers["Content-Type"] = "application/json"

        response = self.sendPutRequest(
            url=apiPath,
            loginSession=None,
            data=json.dumps(payload),
            injectHeadersFn=injectHeadersFn
        )

        if response.status_code != 200:
            raise Exception(
                f"Error updating {apiPath} "
                f"({response.status_code} - {response.text})"
            )

        return json.loads(response.text)
