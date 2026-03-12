import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

class FeatureEngineer(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        brand_counts = X['brand_name'].value_counts()
        self.rare_brands = brand_counts[brand_counts < 30].index
        self.bool_cols = ['has_5g','has_nfc','has_ir_blaster',
             'foldable_display','dual_display',
             'extended_memory_available']
        pro_brand_counts = X['processor_brand'].value_counts()

        self.pro_rare_brands = pro_brand_counts[pro_brand_counts < 20].index

        self.drop_col = ['has_5g','model','link','has_nfc','has_ir_blaster','num_cores','processor_speed','fast_charging_available','battery_capacity','battery_category',
            'fast_charging','ram_capacity','primary_camera_front','primary_camera_rear','dual_display','ram_storage_ratio','total_memory','res_width','res_height','resolution','screen_size','refresh_rate','foldable_display','num_rear_cameras','num_front_cameras',
            ]
        return self

    def transform(self, X):
        df = X.copy()

        df['brand_name'] = df['brand_name'].replace(self.rare_brands, 'other')

        df['res_width'] = df['resolution'].str.split('x').str[0].astype(int)
        df['res_height'] = df['resolution'].str.split('x').str[1].astype(int)
        df['ppi'] = ((df['res_width']**2 + df['res_height']**2)**0.5) / df['screen_size']

        df[self.bool_cols] = df[self.bool_cols].astype(int)
        df['premium_features'] = (df['has_5g'] +df['has_nfc'] +df['has_ir_blaster'])
        
        df['processor_brand'] = df['processor_brand'].replace(self.pro_rare_brands, 'other')

        df['cpu_power'] = df['processor_speed'] * df['num_cores']

        df['performance_score'] = df['cpu_power'] * df['ram_capacity']

        df['battery_category'] = pd.cut(
            df['battery_capacity'],
            bins=[0,4000,5000,6000,10000],
            labels=['small','medium','large','extra_large']
        )

        df['charging_efficiency'] = df['fast_charging'] / df['battery_capacity']

        df['ram_storage_ratio'] = df['ram_capacity'] / df['internal_memory']

        df['total_memory'] = df['ram_capacity'] + df['internal_memory']

        df['display_score'] = df['ppi'] * df['refresh_rate']
        df['num_front_cameras'] = df['num_front_cameras'].astype('float64')
        df['total_cameras'] = df['num_rear_cameras'] + df['num_front_cameras']

        df['special_display'] = df['foldable_display'] + df['dual_display']

        df['total_camera_mp'] = df['primary_camera_rear'] + df['primary_camera_front']

        df.drop(columns=self.drop_col,inplace=True)

        return df