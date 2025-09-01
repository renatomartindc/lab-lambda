import json
import boto3
from datetime import datetime

def lambda_handler(event, context):
    print(f"Event recibido: {json.dumps(event)}")
    
    # Procesar evento
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    response = {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({
            'message': 'Hola desde Lambda!',
            'timestamp': current_time,
            'event_info': {
                'source': event.get('source', 'unknown'),
                'detail_type': event.get('detail-type', 'unknown')
            }
        })
    }
    
    return response