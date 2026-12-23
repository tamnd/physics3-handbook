---
title: "Thực hành: cân lỗ đen"
source: content/A1-astronomy/10-milky-way/07-mwy-s2-lab.md
source_hash: 3fd5033f
translator: agent:m1ch08
reviewed_by: ""
---

Suốt 25 năm, hai nhóm đã đo vị trí của ngôi sao S2 trên bầu trời, so với nguồn vô tuyến Sgr A*. Mỗi đêm thêm một dòng vào một bảng: ngày đo và hai độ lệch tính bằng mili giây cung. @sec:mwy-centre đã lấy chu kì và kích thước quỹ đạo từ các bài báo và tìm ra bốn triệu mặt trời. Liệu ta có tự tìm ra chúng được không, chỉ từ cái bảng, với một cây thước và một phép khớp bình phương tối thiểu?

Quỹ đạo trên bầu trời không phải là quỹ đạo thật. Mặt phẳng quỹ đạo nằm nghiêng, và ta nhìn thấy bóng của nó trên bầu trời, một elip có hình dạng khác. Bài thực hành này trước hết khớp elip đó. Sau đó nó dùng một tính chất của elip nghiêng để gỡ bỏ độ nghiêng, và định luật thứ ba theo đơn vị Mặt Trời, @eq:mwy-kepler-solar, cho ra khối lượng.

## Bản ghi

Bảng của Gillessen và các đồng nghiệp cho 145 vị trí của S2, từ 1992,224 tới 2016,530 [@gillessen2017]. 11 vị trí đầu là từ kính NTT, 133 từ kính VLT và một từ kính Gemini. Sách giữ một bản sao trong `data/A1/gravity-s2/`, ở tệp `extract/s2-astrometry.csv`. Mỗi dòng chứa ngày đo tính bằng năm, độ lệch $x$ theo xích kinh, dương về phía đông, độ lệch $y$ theo xích vĩ, và sai số của chúng.

Sáu dòng của bảng:

| Ngày | $x$ (mas) | $\sigma_x$ (mas) | $y$ (mas) | $\sigma_y$ (mas) | Kính |
| --- | --- | --- | --- | --- | --- |
| 1992,224 | $-9{,}9$ | 3,7 | 170,2 | 3,8 | NTT |
| 2001,502 | $-52{,}4$ | 3,2 | 22,0 | 1,6 | NTT |
| 2003,454 | 38,9 | 0,4 | 79,7 | 0,4 | VLT |
| 2007,687 | 0,4 | 0,6 | 173,9 | 0,6 | VLT |
| 2010,679 | $-34{,}2$ | 0,4 | 174,4 | 0,4 | VLT |
| 2016,530 | $-65{,}1$ | 0,5 | 62,7 | 0,5 | VLT |

Sai số của VLT nhỏ hơn một mili giây cung, cỡ một đồng xu ở khoảng cách $\qty{4000}{km}$. Quỹ đạo trải khoảng 200 mili giây cung, nên mỗi vị trí chính xác tới hơn một phần trăm quỹ đạo.

## Một elip nghiêng

Nhìn nghiêng, một đường tròn trông như một elip, và một elip trông như một elip khác. Tâm của nó biến thành tâm của elip mới. Nhưng tiêu điểm thì không biến thành tiêu điểm. Sgr A* nằm ở tiêu điểm thật, nên trên bầu trời nó nằm lệch khỏi tiêu điểm của elip mà ta nhìn thấy.

Có một tính chất còn giữ được qua độ nghiêng. Các điểm nằm trên một đường thẳng vẫn nằm trên một đường thẳng, và tỉ số các độ dài dọc theo đường đó không đổi. Trên quỹ đạo thật, đường từ tâm qua tiêu điểm chạy tới cận điểm. Tiêu điểm nằm ở một phần $e$ của quãng đường đó, vì khoảng cách từ nó tới tâm là $ae$. Vậy trên bầu trời, hãy vẽ đường từ tâm C của elip qua Sgr A*, và gọi Q là điểm nó cắt elip. Tỉ số của hai độ dài là tâm sai thật:
$$ e = \frac{|\mathrm{C}\,\mathrm{Sgr\,A^*}|}{|\mathrm{CQ}|} . $$ {#eq:mwy-eccentricity}

Kích thước thật cần thêm một bước. Mũi tên $\mathbf{p}$ từ C tới Q là ảnh của bán trục lớn thật. Mũi tên $\mathbf{q}$ là nửa dây cung qua C song song với tiếp tuyến tại Q. Nó là ảnh của bán trục nhỏ thật, có độ dài $a\sqrt{1-e^2}$. Trong không gian hai trục vuông góc với nhau, và mỗi trục có một phần $z$ dọc theo đường ngắm mà ta không nhìn thấy. Điều này cho ba điều kiện cho ba ẩn $a$, $z_1$ và $z_2$:
$$ p^2 + z_1^2 = a^2 , \qquad q^2 + z_2^2 = a^2(1-e^2) , \qquad \mathbf{p}\cdot\mathbf{q} + z_1 z_2 = 0 . $$
Lấy $z_1 z_2$ từ điều kiện thứ ba, bình phương lên rồi thay vào hai điều kiện đầu. Khi đó
$$ (a^2 - p^2)\left(a^2(1-e^2) - q^2\right) = (\mathbf{p}\cdot\mathbf{q})^2 , $$ {#eq:mwy-deproject}
một phương trình bậc hai theo $a^2$. Nghiệm lớn hơn của nó cho $a$.

## Bài thực hành

::: lab lab:mwy-sgr-a-mass (Cân lỗ đen ở tâm thiên hà) {kind=data data=gravity-s2}
*Mục tiêu.* Tìm chu kì và bán trục lớn của quỹ đạo S2 từ các vị trí của nó trên bầu trời. Sau đó tìm khối lượng của Sgr A* theo định luật thứ ba, @eq:kepler-third-law, trong đơn vị Mặt Trời.

*Dụng cụ.* Một máy tính có bảng tính hoặc Python.

*Dữ liệu.* 145 vị trí của S2 trong `data/A1/gravity-s2/extract/s2-astrometry.csv` [@gillessen2017]. Các cột là ngày đo tính bằng năm, $x$ và $y$ tính bằng mili giây cung cùng sai số của chúng, và kính thiên văn.

*Phân tích.*

1. Vẽ $y$ theo $x$, với $x$ tăng về bên trái, như trên bầu trời. Đánh dấu Sgr A* ở gốc tọa độ.
2. Lấy 133 điểm của VLT, vì các điểm NTT cũ hơn tản mát hơn. Khớp elip $A x^2 + B xy + C y^2 + D x + E y = 1$ với chúng bằng phương pháp bình phương tối thiểu. Năm ẩn số xuất hiện ở dạng tuyến tính, nên đây là một phép khớp tuyến tính. Tìm tâm của elip, nơi građien của vế trái bằng không.
3. Vẽ đường từ tâm qua gốc tọa độ tới elip, và tìm $e$ theo @eq:mwy-eccentricity.
4. Tìm $\mathbf{p}$ và $\mathbf{q}$, và giải @eq:mwy-deproject để có $a$ tính bằng mili giây cung.
5. Tìm hai đoạn của bản ghi, cách nhau chừng 16 năm, khi S2 đi qua cùng một phần của elip. Độ dời thời gian đặt đoạn này chồng lên đoạn kia là chu kì $P$.
6. Đổi $a$ ra đơn vị thiên văn ở $\qty{8.3}{kpc}$, và tìm $M$ theo @eq:mwy-kepler-solar.

*Kết quả.* @fig:mwy-lab-s2 cho thấy các vị trí và elip đã khớp. Tâm của elip cách Sgr A* $83.6\ \mathrm{mas}$, và đường qua cả hai cắt elip ở cách tâm $95.5\ \mathrm{mas}$. Từ đó $e = 83.6/95.5 = 0.875$. Rồi @eq:mwy-deproject cho $a = 121.4\ \mathrm{mas}$, với quỹ đạo nghiêng 44 độ so với bầu trời. Các điểm NTT từ 1992 tới 2000 rơi đúng lên vết của VLT 16,04 năm sau, nên $P = \qty{16.04}{yr}$. Ở $\qty{8.3}{kpc}$ bán trục lớn là $0.1214 \times 8300 = \qty{1008}{au}$, và $M = 1008^3/16.04^2 = 4.0 \times 10^6\,M_\odot$.

Các phép khớp đầy đủ cho $4.3 \times 10^6\,M_\odot$ [@gravity2022]. Giá trị $a$ của ta thiếu 3 phần trăm so với $125.5\ \mathrm{mas}$ của phép khớp đầy đủ [@gillessen2017], và lũy thừa ba làm khối lượng thấp đi khoảng 10 phần trăm. Một phép khớp đơn giản theo các vị trí đã đến gần giá trị tốt nhất trong vòng một phần mười.

::: figure fig:mwy-lab-s2 {fig=a1-10-lab-s2 width=1}
Bài thực hành với các vị trí của S2 [@gillessen2017]. Bên trái: elip khớp với 133 vị trí đo bằng VLT, cùng tâm $C$ của nó, Sgr A* và ảnh $Q$ của cận điểm. Từ đó $e = 83.6/95.5 = 0.875$, và hai nửa đường kính $\mathbf{p}$, $\mathbf{q}$ cho $a = 121.4\ \mathrm{mas}$. Bên phải: xích vĩ của S2 theo thời gian. Các điểm NTT của thập niên 1990, dời muộn đi 16,04 năm, rơi đúng lên đường của VLT từ 2008 tới 2016.
:::

@fig:mwy-lab-kepler đặt kết quả bên cạnh các hành tinh. Trên thang lôgarit, mọi quỹ đạo quanh cùng một khối lượng nằm trên một đường có độ dốc $3/2$, và đường đó dời đi theo khối lượng. Các hành tinh nằm trên đường của một khối lượng Mặt Trời, như ở @fig:kep-third-law. Các sao S nằm trên một đường cao hơn hơn một triệu lần về khối lượng.

::: figure fig:mwy-lab-kepler {fig=a1-10-lab-kepler width=0.8}
Định luật thứ ba của Kepler trên thang lôgarit cho ba khối lượng: bốn vệ tinh lớn của Sao Mộc (chấm rỗng), các hành tinh quanh Mặt Trời, và mười sao S quanh Sgr A*. Mỗi đường nét đứt là $P^2 = a^3/M$ cho một khối lượng, một đường có độ dốc $3/2$. Các sao S nằm trên đường của $4.4 \times 10^6\,M_\odot$, với S2 có màu. So sánh với @fig:kep-third-law.
:::

*Điều phương pháp không làm được.* Riêng các vị trí không cho biết phía nào của quỹ đạo ở gần ta. Hai cách nghiêng, về phía ta và ra xa ta, cho cùng một elip trên bầu trời, và các vận tốc xuyên tâm ở @fig:mwy-s2-rv quyết định giữa hai cách. Phương pháp cũng cần khoảng cách. Khối lượng tăng theo lập phương của khoảng cách, nên $\qty{0.1}{kpc}$ giữa 8,2 và $\qty{8.3}{kpc}$ làm nó đổi 4 phần trăm. Các phép khớp đầy đủ dùng cả vận tốc xuyên tâm để tìm khoảng cách [@gravity2019]. Cuối cùng, elip Kepler là quỹ đạo theo hấp dẫn Newton. Sự xoay 12 phút cung sau mỗi vòng (@fig:mwy-precession) quá nhỏ để thấy được trong một vòng rưỡi.
:::

::: simulation sim:mwy-orbit (Một quỹ đạo giống quỹ đạo của S2) {sim=orbit}
Chương trình `sims/M1/orbit` của M1 tích phân chuyển động của hai vật theo hấp dẫn Newton, trong hệ đơn vị có $G = 1$. Chạy nó với tâm sai $e = 0.88$ của S2 và một khối lượng thứ hai nhỏ, rồi vẽ một quỹ đạo từ tệp `track.csv`. Ngôi sao đi phần lớn elip một cách chậm rãi và vụt quanh tiêu điểm gần cận điểm. Các phép kiểm tra của nó xác nhận chu kì khớp với định luật thứ ba tới một phần triệu.
:::
