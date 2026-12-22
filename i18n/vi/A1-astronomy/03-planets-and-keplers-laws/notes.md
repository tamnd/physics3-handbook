---
title: Ghi chú
source: content/A1-astronomy/03-planets-and-keplers-laws/notes.md
source_hash: "cac607c9"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

Các hành tinh đã được dự đoán từ lâu trước khi có ai vẽ một hình ảnh về không gian. Người Babylon ghi chép về các hành tinh trong nhiều thế kỉ. Từ các chu kì ngày, họ có thể dự đoán các điểm dừng cùng những lần xuất hiện đầu tiên và cuối cùng của chúng. Một chu kì loại đó là tám năm của Sao Kim trong @exr:kep-venus-period. Người Hy Lạp muốn có một hình học. Trong cuốn *Almagest* khoảng năm 150, Ptolemy cho mỗi hành tinh một đường tròn nhỏ, ngoại luân, được mang quanh Trái Đất trên một đường tròn lớn. Ông chỉnh kích thước cùng tốc độ của chúng cho khớp với các quan sát [@ptolemy1998]. Các mô hình dự đoán vị trí các hành tinh chính xác đến khoảng một độ, kém hơn với Sao Hỏa, và chúng được dùng trong mười bốn thế kỉ.

Copernicus xuất bản *De revolutionibus* năm 1543, năm ông mất [@copernicus1543]. Các đường tròn của ông không chính xác hơn của Ptolemy, và ông vẫn cần các đường tròn nhỏ để khớp với các quan sát. Điều mà việc đặt Mặt Trời ở tâm mang lại cho ông là trật tự. Trong các mô hình của Ptolemy, một đường tròn của mỗi hành tinh chuyển động đồng bộ với Mặt Trời, và kích thước của mỗi mô hình là tùy ý. Khi Mặt Trời ở tâm, đường tròn đó trở thành quỹ đạo của Trái Đất, và các vòng trở thành hình ảnh phản chiếu chuyển động của chính chúng ta. Khi đó kích thước của mọi quỹ đạo được suy ra theo cùng một đơn vị. Goldstein cho rằng trật tự này, với các chu kì tăng theo khoảng cách, là một lí do chính khiến Copernicus giữ Mặt Trời ở tâm [@goldstein2002].

Tycho Brahe, người bác bỏ một Trái Đất chuyển động, đã đo các hành tinh chính xác hơn bất kì ai trước khi có kính thiên văn. Kepler dùng dữ liệu của ông về Sao Hỏa để tìm ra hai định luật đầu tiên [@kepler1609], và mười năm sau là định luật thứ ba [@kepler1619]. M1 kể phần đó của câu chuyện (M1, @xp:tycho-mars) và suy ra các định luật từ định luật hấp dẫn của Newton.

Chính Kepler đặt Mặt Trời ở khoảng 3500 bán kính Trái Đất, bằng một phần bảy khoảng cách thật. Thị sai Mặt Trời một phút cung của ông là một giới hạn trên, gần với góc nhỏ nhất mà các dụng cụ của Tycho có thể thấy [@vanhelden1985]. Kính thiên văn và thị sai của Sao Hỏa năm 1672 đưa khoảng cách đến gần giá trị thật (@sec:kep-au). Các lần đi qua năm 1761 và 1769 là một trong những dự án lớn đầu tiên của khoa học quốc tế. Các chính phủ đối địch gửi hàng trăm người quan sát đi khắp thế giới, và lần đi qua thứ nhất diễn ra giữa một cuộc chiến tranh. Các phép đo thời gian của họ vẫn tản mát trong vài phần trăm, do hiệu ứng giọt đen và mép mờ của Sao Kim. Việc kết hợp chúng kéo dài suốt một thế kỉ [@teets2003].

## Ứng dụng ngày nay

Vị trí các hành tinh trong chương này lấy từ đâu? Chúng lấy từ JPL Horizons [@horizons2026], hệ thống tích phân đồng thời chuyển động của Mặt Trời, các hành tinh, Mặt Trăng và hàng trăm tiểu hành tinh. Mô hình này được khớp với các phép đo khoảng cách bằng radar, việc theo dõi tàu vũ trụ và các phép đo khoảng cách bằng laser tới Mặt Trăng. Chương trình `skychart` dùng một mô hình đơn giản hơn: một elip cho mỗi hành tinh, với các yếu tố thay đổi chậm theo thời gian. Mô hình đó chính xác đến vài phút cung từ năm 1800 đến năm 2050 [@standish2026]. Các phần mềm cung thiên văn và các ứng dụng điện thoại dùng một trong hai mô hình đó.

Chu kì giao hội vẫn quy định lịch của các chuyến du hành vũ trụ. Một tàu thăm dò tới Sao Hỏa dùng quỹ đạo chuyển Hohmann của M1 (M1, @sec:hohmann). Cách này chỉ thực hiện được khi Trái Đất và Sao Hỏa ở đúng góc với nhau. Điều đó xảy ra mỗi chu kì giao hội một lần, nên các cửa sổ phóng tới Sao Hỏa mở ra cứ 26 tháng một lần.

Đơn vị thiên văn và các khối lượng vẫn sống trong các bảng lịch thiên văn. JPL khớp các bảng vị trí các hành tinh của mình với các phép đo khoảng cách bằng radar và việc theo dõi các tàu vũ trụ, tính bằng mét và giây. Các bảng liệt kê tích $GM$ của mỗi vật, được biết chính xác hơn khối lượng nhiều. Hiệp hội Thiên văn Quốc tế cố định một giá trị danh định của $GM_\odot$ cho công việc của các nhà thiên văn về Mặt Trời và các ngôi sao [@prsa2016]. Radar vẫn được dùng. Các ăng-ten ở Goldstone đo khoảng cách đến các tiểu hành tinh bay qua gần Trái Đất chính xác đến vài mét và xác định quỹ đạo của chúng cho hàng chục năm tới.
