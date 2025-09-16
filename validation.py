class Validation():
    def __init__(self):
        pass
    
    def join_data(self,data):
        manifest = data.get('manifest')
        result = data.get('result')

        if not manifest or not result:
            raise ValueError("Missing 'manifest' or 'result' in API response")

        columns = [col['name'] for col in manifest['schema']['columns']]
        rows = result['data_array']

        ## Joining the Headers and Row Values
        merged = [dict(zip(columns,row)) for row in rows]
        
        return merged