from flask import Flask, request, jsonify, render_template, send_file
from flask_cors import CORS
from parser import LeadParser
import json
import csv
import io
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

app = Flask(__name__, template_folder='../templates', static_folder='../static')
CORS(app)

parser = LeadParser()

@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html')

@app.route('/api/parse', methods=['POST'])
def parse_urls():
    """API endpoint для парсинга URL"""
    try:
        data = request.get_json()
        urls = data.get('urls', [])

        if not urls:
            return jsonify({'error': 'URLs list is empty'}), 400

        # Валидация URLs
        valid_urls = []
        for url in urls:
            url = url.strip()
            if url and (url.startswith('http://') or url.startswith('https://')):
                valid_urls.append(url)

        if not valid_urls:
            return jsonify({'error': 'No valid URLs provided'}), 400

        # Парсинг
        results = parser.parse_sync(valid_urls)

        return jsonify({
            'status': 'success',
            'results': results,
            'total': len(results)
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/export/json', methods=['POST'])
def export_json():
    """Экспорт в JSON"""
    try:
        data = request.get_json()
        results = data.get('results', [])

        json_data = json.dumps(results, ensure_ascii=False, indent=2)

        buffer = io.BytesIO()
        buffer.write(json_data.encode('utf-8'))
        buffer.seek(0)

        return send_file(
            buffer,
            mimetype='application/json',
            as_attachment=True,
            download_name=f'leads_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/export/csv', methods=['POST'])
def export_csv():
    """Экспорт в CSV"""
    try:
        data = request.get_json()
        results = data.get('results', [])

        output = io.StringIO()
        writer = csv.writer(output)

        # Заголовки
        writer.writerow(['URL', 'Status', 'Emails', 'Phones', 'Addresses', 'Socials', 'Error'])

        # Данные
        for result in results:
            writer.writerow([
                result.get('url', ''),
                result.get('status', ''),
                '; '.join(result.get('emails', [])),
                '; '.join(result.get('phones', [])),
                '; '.join(result.get('addresses', [])),
                '; '.join(result.get('socials', [])),
                result.get('error', '')
            ])

        buffer = io.BytesIO()
        buffer.write(output.getvalue().encode('utf-8-sig'))
        buffer.seek(0)

        return send_file(
            buffer,
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'leads_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/export/excel', methods=['POST'])
def export_excel():
    """Экспорт в Excel"""
    try:
        data = request.get_json()
        results = data.get('results', [])

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Leads"

        # Стили для заголовков
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")

        # Заголовки
        headers = ['URL', 'Status', 'Emails', 'Phones', 'Addresses', 'Socials', 'Error']
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')

        # Данные
        for row_idx, result in enumerate(results, 2):
            ws.cell(row=row_idx, column=1, value=result.get('url', ''))
            ws.cell(row=row_idx, column=2, value=result.get('status', ''))
            ws.cell(row=row_idx, column=3, value='\n'.join(result.get('emails', [])))
            ws.cell(row=row_idx, column=4, value='\n'.join(result.get('phones', [])))
            ws.cell(row=row_idx, column=5, value='\n'.join(result.get('addresses', [])))
            ws.cell(row=row_idx, column=6, value='\n'.join(result.get('socials', [])))
            ws.cell(row=row_idx, column=7, value=result.get('error', ''))

        # Автоширина колонок
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width

        buffer = io.BytesIO()
        wb.save(buffer)
        buffer.seek(0)

        return send_file(
            buffer,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'leads_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
