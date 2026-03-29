import requests
from bs4 import BeautifulSoup
import os # Thư viện để làm việc với hệ điều hành, bao gồm tạo thư mục và đường dẫn

def get_webpage_text(url):

try:
response = requests.get(url)
#response.raise_for_status()
soup = BeautifulSoup(response.text, 'html.parser')
paragraphs = soup.find_all('p') #soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
page_text = ""
for p in paragraphs:
page_text += p.get_text(separator=' ', strip=True) + "\n"

return page_text

except requests.exceptions.RequestException as e:
print(f"Lỗi khi yêu cầu trang web: {e}")
return None
except Exception as e:
print(f"Đã xảy ra lỗi: {e}")
return None

def save_text_to_file(text_content, filename="output.txt", directory="data"):

# Tạo đường dẫn đầy đủ đến thư mục
output_directory = os.path.join(os.getcwd(), directory)
# Kiểm tra và tạo thư mục nếu nó chưa tồn tại
if not os.path.exists(output_directory):
os.makedirs(output_directory)
print(f"Đã tạo thư mục: {output_directory}")
# Tạo đường dẫn đầy đủ đến tệp
file_path = os.path.join(output_directory, filename)

try:
with open(file_path, 'w', encoding='utf-8') as f:
f.write(text_content)
print(f"Nội dung đã được lưu vào tệp: {file_path}")
except IOError as e:
print(f"Lỗi khi ghi tệp: {e}")

# URL của trang web Báo Dân trí
url = "https://dantri.com.vn/kinh-doanh/hon-17-trieu-ty-dong-tin-dung-bom-ra-nen-kinh-te-sau-nua-nam-20250708110207981.htm"

# Lấy nội dung văn bản
text_content = get_webpage_text(url)

# Nếu lấy được nội dung, hãy lưu nó vào tệp
if text_content:
save_text_to_file(text_content, filename="dantri_article.txt", directory="data")