---
title: Ghi chú
source: content/A1-astronomy/08-hr-diagram/notes.md
source_hash: "38005a64"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

Hearnshaw kể lại thế kỉ đầu tiên của quang phổ học sao, bắt đầu từ lời khẳng định năm 1835 của Comte rằng ta sẽ không bao giờ biết các ngôi sao làm bằng gì [@hearnshaw2010]. Các trang của ông về Harvard theo dõi các tấm ảnh của Pickering, các loại của Fleming và Cannon, và các vạch hẹp mà Maury tách riêng. Chúng cũng nói về lí thuyết ion hoá của Saha và luận án của Payne [@hearnshaw2010, pp. 92-95].

Bài báo năm 1921 của Saha xếp các loại Harvard theo một thang nhiệt độ bằng phương trình ion hoá của ông [@saha1921].

Bài báo của Russell trên Nature ra làm ba phần vào năm 1914. Nó đặt các sao đã biết thị sai lên một đồ thị cấp sao tuyệt đối theo loại quang phổ [@russell1914]. Những đồ thị như vậy nay mang tên ông và tên Hertzsprung.

Atlas năm 1943 của Morgan, Keenan và Kellman là một cuốn sách ảnh chụp phổ, kèm ghi chú ngắn cho mỗi loại quang phổ [@morgan1943]. Nó được đọc miễn phí, và các lớp độ trưng của nó vẫn còn được dùng.

Bessel tìm ra sự lắc lư của Sirius năm 1844 và nhà Clark nhìn thấy sao đồng hành của nó năm 1862. Bond và các đồng nghiệp kể lại cả hai bước trước khi khớp quỹ đạo [@bond2017]. Năm 1889 Pickering thấy rằng các vạch của Mizar A tách ra rồi nhập lại sau mỗi 104 ngày. Đó là sao đôi quang phổ đầu tiên [@fraknoi2022, Section 18.2].

## Ứng dụng ngày nay

Gaia biến biểu đồ HR thành một bản đồ với hàng triệu ngôi sao. Các biểu đồ đầu tiên của Gaia DR2, của Gaia Collaboration, Babusiaux và cộng sự, cho thấy dãy chính, các sao khổng lồ và các sao lùn trắng thật chi tiết [@babusiaux2018]. Các bộ lọc trong bài báo của họ làm sạch biểu đồ của @fig:hrd-gaia-100pc.

Kho dữ liệu của Gaia trả lời các truy vấn viết bằng ADQL, một dạng SQL cho các bảng của bầu trời, và ai cũng có thể gửi một truy vấn [@vallenari2023]. Trường `random_index` của nó cho phép một truy vấn rút ra một mẫu công bằng với kích thước bất kì. Bài thực hành của @sec:hrd-gaia-lab dùng nó để đưa các ngôi sao trong $\qty{100}{pc}$ vào một tệp nhỏ. Chương trình `hrdiagram` và phiên bản trên trang web của @fig:hrd-lab-diagram tái tạo mọi số đếm của bài thực hành.

Pecaut và Mamajek liệt kê chỉ số màu, nhiệt độ và hiệu chỉnh toàn phần của sao lùn trung bình ở mỗi loại quang phổ [@pecaut2013]. Nhiều hình trong chương này dùng bảng của họ. Điểm không của $M_\mathrm{bol}$, do IAU ấn định năm 2015, biến mọi cấp sao toàn phần thành một số đo công suất tính bằng oát [@mamajek2015].

Bond và các đồng nghiệp đo quỹ đạo của Sirius A và B bằng Kính thiên văn Không gian Hubble và từ mặt đất. Cùng với phổ của sao lùn trắng, họ cho bán kính của nó với sai số nội tại 0,6 phần trăm [@bond2017, Section 8].

Torres, Andersen và Giménez kiểm tra mọi sao đôi trong danh sách của họ theo cùng các quy tắc. Họ chỉ giữ lại các sao có khối lượng và bán kính được biết tới 3 phần trăm [@torres2010]. Bảng của họ là phép thử cho các mô hình cấu trúc sao. Một mô hình sao phải cho đúng bán kính và nhiệt độ của mỗi ngôi sao tại khối lượng đo được của nó.

Babusiaux và cộng sự cũng vẽ biểu đồ HR của hàng chục cụm sao mở từ Gaia DR2, cùng các thành viên, khoảng cách và tuổi của chúng [@babusiaux2018]. @fig:hrd-clusters lấy ba cụm trong số đó.

## Sách khác

- Sách mở OpenStax trình bày các loại quang phổ ở Mục 17.3 và biểu đồ HR ở Mục 18.4, ở mức của chương này [@fraknoi2022, Sections 17.3 and 18.4].
- Carroll và Ostlie dẫn ra các phương trình Boltzmann và Saha và áp dụng chúng cho các vạch hiđrô, ở mức của một khoá học thứ hai [@carroll2007, Chapter 8].
- Sách OpenStax cân các ngôi sao trong các sao đôi và đưa ra hệ thức khối lượng - độ trưng ở Mục 18.2. Sách trình bày các cụm sao và tuổi của chúng ở các Mục 22.1 đến 22.3 [@fraknoi2022, Sections 18.2 and 22.1 to 22.3].

## Thảo luận

- Thứ tự O B A F G K M của Cannon trông ngẫu nhiên với một người mới đọc. Ngày nay bạn có đặt lại tên các loại không? Điều gì sẽ mất đi?
- Các phụ nữ ở Harvard phân loại hàng trăm nghìn phổ bằng mắt. Bao nhiêu phần khoa học của một danh mục nằm trong công việc phân loại?
- Payne nghi ngờ chính kết quả của mình rằng các sao phần lớn là hiđrô. Khi nào một nhà khoa học nên tin một kết quả trái với điều mọi người đều tin?
- Hầu như mọi khối lượng của một ngôi sao đều đến từ một sao đôi. Hãy nêu một đại lượng khác mà ta chỉ đo được theo cặp hoặc theo nhóm.
- Các sao sáng nhất trên bầu trời là những loại sao hiếm. Hãy nêu một lĩnh vực khác mà các ví dụ dễ thấy nhất cho một bức tranh sai về toàn thể.
- Biểu đồ HR vẽ hai con số mà ta đo được. Vì sao các sao lại dồn vào một dải, chứ không lấp đầy đồ thị?
- Một phép cắt theo sai số của thị sai giữ lại các sao sạch và làm mất các sao thật. Khi nào bạn muốn một mẫu sạch, và khi nào một mẫu đầy đủ?

## Đi tiếp đến đâu

Khối lượng của một ngôi sao quyết định vị trí của nó trên dãy chính, độ trưng và thời gian sống của nó. Điểm rẽ của một cụm cho biết tuổi của cụm. Chương 9 theo dõi các sao rời khỏi dãy chính, và giải thích các sao khổng lồ và sao lùn trắng mà chương này chỉ đặt vào chỗ.
