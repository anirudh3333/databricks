#Declative piplines

from pyspark import pipelines as dp
from pyspark.sql.functions import col

#create a source
@dp.materialized_view
def source():
    return spark.read.table('anicata.anischema.uses')

#create empty streaming table
dp.create_streaming_table(
    name='target'
)

#create auto cdc flow
dp.create_auto_cdc_flow(
    source='source',
    target='target',
    keys=['id'],
    sequence_by=col('id'),
    stored_as_scd_type = 2
)