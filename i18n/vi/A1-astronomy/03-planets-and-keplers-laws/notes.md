---
title: Ghi chú
source: content/A1-astronomy/03-planets-and-keplers-laws/notes.md
source_hash: "003a9d21"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

Người Babylon ghi chép về các hành tinh trong nhiều thế kỉ và có thể dự đoán các điểm dừng cùng những lần xuất hiện đầu tiên và cuối cùng của chúng từ các chu kì ngày, hoàn toàn không cần một hình ảnh nào về không gian: một chu kì loại đó là tám năm của Sao Kim trong @exr:kep-venus-period. Người Hy Lạp muốn có một hình học. Trong cuốn *Almagest* khoảng năm 150, Ptolemy cho mỗi hành tinh một đường tròn nhỏ, ngoại luân, được mang quanh Trái Đất trên một đường tròn lớn, và chỉnh kích thước cùng tốc độ của chúng cho khớp với các quan sát [@ptolemy1998]. Các mô hình dự đoán vị trí các hành tinh chính xác đến khoảng một độ, kém hơn với Sao Hỏa, và chúng được dùng trong mười bốn thế kỉ.

Copernicus xuất bản *De revolutionibus* năm 1543, năm ông mất [@copernicus1543]. Các đường tròn của ông không chính xác hơn của Ptolemy, và ông vẫn cần các đường tròn nhỏ để khớp với các quan sát. Điều mà việc đặt Mặt Trời ở tâm mang lại cho ông là trật tự. Trong các mô hình của Ptolemy, một đường tròn của mỗi hành tinh chuyển động đồng bộ với Mặt Trời, và kích thước của mỗi mô hình là tùy ý. Khi Mặt Trời ở tâm, đường tròn đó trở thành quỹ đạo của Trái Đất, các vòng trở thành hình ảnh phản chiếu chuyển động của chính chúng ta, và kích thước của mọi quỹ đạo được suy ra theo cùng một đơn vị. Goldstein cho rằng trật tự cố định này, với các chu kì tăng theo khoảng cách, là một lí do chính khiến Copernicus giữ Mặt Trời ở tâm [@goldstein2002].

Tycho Brahe, người bác bỏ một Trái Đất chuyển động, đã đo các hành tinh chính xác hơn bất kì ai trước khi có kính thiên văn. Kepler dùng dữ liệu của ông về Sao Hỏa để tìm ra hai định luật đầu tiên [@kepler1609], và mười năm sau là định luật thứ ba [@kepler1619]. M1 kể phần đó của câu chuyện (M1, @xp:tycho-mars) và suy ra các định luật từ định luật hấp dẫn của Newton.

## Ứng dụng ngày nay

Vị trí các hành tinh trong chương này lấy từ JPL Horizons [@horizons2026], hệ thống tích phân đồng thời chuyển động của Mặt Trời, các hành tinh, Mặt Trăng và hàng trăm tiểu hành tinh, được khớp với các phép đo khoảng cách bằng radar, việc theo dõi tàu vũ trụ và các phép đo khoảng cách bằng laser tới Mặt Trăng. Chương trình `skychart` dùng một mô hình đơn giản hơn: một elip cho mỗi hành tinh, với các yếu tố thay đổi chậm theo thời gian, chính xác đến vài phút cung từ năm 1800 đến năm 2050 [@standish2026]. Các phần mềm cung thiên văn và các ứng dụng điện thoại dùng một trong hai mô hình đó.

Chu kì giao hội vẫn quy định lịch của các chuyến du hành vũ trụ. Một tàu thăm dò tới Sao Hỏa dùng quỹ đạo chuyển Hohmann của M1 (M1, @sec:hohmann), chỉ thực hiện được khi Trái Đất và Sao Hỏa ở đúng góc với nhau. Điều đó xảy ra mỗi chu kì giao hội một lần, nên các cửa sổ phóng tới Sao Hỏa mở ra cứ 26 tháng một lần.
