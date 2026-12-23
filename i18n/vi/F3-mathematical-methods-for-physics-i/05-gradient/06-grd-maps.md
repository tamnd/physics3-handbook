---
title: Gradient trên bản đồ thật
source: content/F3-mathematical-methods-for-physics-i/05-gradient/06-grd-maps.md
source_hash: "84f1dd77"
translator: agent
reviewed_by: ""
---

Một ngọn đồi thật không có công thức nào cả. Bạn chỉ có một bảng độ cao, đo tại các điểm của một lưới, và phải tính gradient từ những con số ấy. Ở đây ta tìm gradient của một ngọn đồi thật, từ các độ cao đo từ không gian.

## Lưới độ cao của một ngọn đồi

Núi Bà Đen ở Tây Ninh, miền Nam Việt Nam, cao khoảng \qty{970}{m}, nhô lên giữa một đồng bằng chỉ cao khoảng \qty{30}{m}. Tháng 2 năm 2000, sứ mệnh Shuttle Radar Topography Mission (SRTM) đã dùng một radar đặt trên tàu con thoi để đo độ cao mặt đất của phần lớn Trái Đất [@farr2007]. Bộ dữ liệu `elevation-hill` là một ô vuông 241 nhân 241 điểm của lưới đó, bao quanh ngọn núi [@nasajpl2013], lấy từ một bản sao công khai của các ô dữ liệu [@tilezen2026]. Các điểm cách nhau một giây cung, tức là \qty{30.887}{m} theo hướng nam bắc và \qty{30.280}{m} theo hướng tây đông ở vĩ độ này. Mỗi độ cao là một số nguyên mét. @fig:grd-srtm-hill vẽ lưới này thành bản đồ.

::: figure fig:grd-srtm-hill {fig=f3-05-srtm-hill width=1}
Núi Bà Đen từ lưới độ cao SRTM (`elevation-hill`). (a) Các độ cao dưới dạng sắc độ xám, với các đường đồng mức cách nhau \qty{100}{m}. Các mũi tên là gradient $\nabla h$ tính bằng sai phân trung tâm trên một lưới điểm thưa, và các đường màu nhấn là các đường dốc nhất từ ba điểm gần đỉnh. (b) Độ cao dọc theo đường đi về phía nam từ đỉnh (nét đứt trong (a)), với các điểm lưới.
:::

Sườn núi khá dốc. Ở những điểm lưới cao hơn \qty{100}{m}, giá trị trung bình của $\lvert \nabla h \rvert$ là 0,51, ứng với góc khoảng $27^\circ$. Từ đỉnh đi về phía nam, qua 60 điểm, tức \qty{1.85}{km}, độ cao giảm từ \qty{969}{m} xuống \qty{98}{m}.

## Sai phân trung tâm

Tại một điểm lưới, các đạo hàm riêng được tính từ bốn điểm kề bên, như trong @fig:grd-stencil. Với bước $\Delta x$ từ tây sang đông và $\Delta y$ từ nam lên bắc, các sai phân trung tâm của @eq:ser-central cho
$$ \frac{\partial h}{\partial x} \approx \frac{h_\mathrm{E} - h_\mathrm{W}}{2\,\Delta x} , \qquad \frac{\partial h}{\partial y} \approx \frac{h_\mathrm{N} - h_\mathrm{S}}{2\,\Delta y} , $$ {#eq:grd-central-gradient}
với $h_\mathrm{E}$, $h_\mathrm{W}$, $h_\mathrm{N}$ và $h_\mathrm{S}$ là độ cao tại các điểm kề bên ở phía đông, tây, bắc và nam. Độ cao tại chính điểm đó không có trong công thức. Từ hai đạo hàm riêng, ta có $\nabla h$ theo @eq:grd-gradient. Bạn cũng có thể lấy bước $k$ điểm thay cho một điểm. Khi đó hãy dùng các điểm ở cách $k$ điểm, với $2k\,\Delta x$ và $2k\,\Delta y$ ở mẫu số.

::: figure fig:grd-stencil {fig=f3-05-stencil width=0.8}
Khuôn sai phân trung tâm trên một lưới độ cao. Đạo hàm riêng theo $x$ dùng các điểm W và E, cách nhau $2\,\Delta x$, và đạo hàm riêng theo $y$ dùng S và N. Chính điểm P không được dùng. Các độ cao là độ cao của điểm trong @ex:grd-srtm-slope, tính bằng mét.
:::

::: example ex:grd-srtm-slope (Độ dốc của một ngọn đồi thật)
Trên lưới SRTM của Núi Bà Đen, điểm P cách đỉnh 12 điểm lưới về phía nam, ở độ cao \qty{826}{m}. Các điểm kề bên có độ cao $h_\mathrm{N} = \qty{838}{m}$, $h_\mathrm{S} = \qty{815}{m}$, $h_\mathrm{E} = \qty{817}{m}$ và $h_\mathrm{W} = \qty{833}{m}$. Các bước là $\Delta x = \qty{30.280}{m}$ và $\Delta y = \qty{30.887}{m}$. Tìm gradient, độ dốc lớn nhất và hướng của đường dốc nhất tại P.

*Ước lượng.* Độ cao thay đổi khoảng \qty{20}{m} trên \qty{60}{m} theo mỗi hướng, nên mỗi đạo hàm riêng gần 0,3, và độ dốc lớn nhất gần $0{,}3\sqrt{2} = 0{,}4$.

*Đạo hàm riêng.* Theo @eq:grd-central-gradient,
$$ \frac{\partial h}{\partial x} \approx \frac{\qty{817}{m} - \qty{833}{m}}{2\,\Delta x} = -0.2642 , \qquad \frac{\partial h}{\partial y} \approx \frac{\qty{838}{m} - \qty{815}{m}}{2\,\Delta y} = 0.3723 . $$

*Gradient.* Độ dốc lớn nhất là
$$ \lvert \nabla h \rvert = \sqrt{0.2642^2 + 0.3723^2} = 0.4565 , $$
ứng với góc $24{,}5^\circ$. Gradient hướng về phía bắc và lệch một chút sang tây, ở góc $\arctan(0{,}2642/0{,}3723) = 35{,}4^\circ$ về phía tây so với hướng bắc, hướng về đỉnh. Đường dốc nhất rời P theo hướng ngược lại, $35{,}4^\circ$ về phía đông so với hướng nam.

*Kiểm tra.* Đỉnh ở đúng phía bắc của P, nhưng gradient lệch $35^\circ$ so với hướng bắc. Sườn này của ngọn đồi không tròn, như bản đồ cho thấy. Lấy bước 2 điểm thay cho 1 điểm, ta được $\lvert \nabla h \rvert = 0{,}447$, gần với 0,4565.
:::

Để vẽ một đường dốc nhất trên lưới, hãy bắt đầu tại một điểm, lấy $-\nabla h$ ở đó, đi một đoạn ngắn theo nó, rồi lặp lại. Giữa các điểm lưới, gradient được tính từ bốn điểm gần nhất, với các trọng số phụ thuộc vào khoảng cách. Đây là cách vẽ @fig:grd-fall-lines, chỉ khác là dùng lưới thay cho công thức. Các đường màu nhấn ở @fig:grd-srtm-hill được vẽ như thế. Mỗi đường vuông góc với các đường đồng mức mà nó cắt, như trong @fig:grd-fall-lines.

## Sai số của lưới

Độ dốc tính từ một lưới đáng tin đến mức nào? Nó có ba sai số, và không bước nào làm cho cả ba cùng nhỏ.

- Sai phân trung tâm bỏ qua số hạng chứa đạo hàm bậc ba của chuỗi Taylor. Theo @eq:ser-difference-errors, sai số này tăng theo bình phương của bước. Bước lớn làm mất các chỗ lồi lõm của mặt đất.
- Mỗi độ cao được làm tròn tới mét, nên có thể sai tới \qty{0.5}{m}. Trên $2\,\Delta x$, một đạo hàm riêng có thể sai tới $\qty{1}{m}/\qty{60.6}{m} = 0{,}017$.
- Các độ cao radar có những sai số riêng, do radar, cây cối và hình dạng mặt đất. Sứ mệnh đặt mục tiêu sai số dưới khoảng \qty{10}{m} giữa các điểm [@farr2007]. Ở đồng bằng quanh ngọn đồi, nơi cao dưới \qty{40}{m}, mặt đất gần như bằng phẳng, vậy mà độ dốc trung bình tính từ hơn ba mươi nghìn điểm lưới là 0,057. Phần lớn giá trị này là nhiễu.

Sai số làm tròn và nhiễu đều là sai số độ cao chia cho bước, nên chúng giảm khi bước tăng. Sai số cắt cụt lại tăng theo bước. Bước tốt nhất nằm ở giữa, và nó tùy thuộc vào địa hình. Hãy cẩn thận với một giá trị $\lvert \nabla h \rvert$ lớn nằm lẻ loi, vì đó thường là nhiễu. Trên lưới của Núi Bà Đen, độ dốc lớn nhất tính với bước một điểm là 1,74, ứng với góc $60^\circ$. Ở đó, độ cao tụt từ \qty{773}{m} ở điểm kề phía tây xuống \qty{668}{m} ở điểm kề phía đông. Với bước 2 điểm, độ dốc tại điểm này là 1,04, và với bước 4 điểm là 0,78. Trong @exr:grd-srtm-step, bạn dùng dữ liệu để xem bước nào tốt nhất.

::: check chk:grd-maps
1. Trên một lưới có bước \qty{30}{m}, độ cao ở phía đông và phía tây của một điểm là \qty{512}{m} và \qty{488}{m}. Độ cao ở phía bắc và phía nam là \qty{500}{m} và \qty{506}{m}. Tìm $\nabla h$ và độ dốc lớn nhất.
2. Vì sao độ dốc tính bằng sai phân trung tâm trên một đồng bằng phẳng lại lớn hơn không?
3. Nếu bước giảm một nửa, sai số cắt cụt và sai số do làm tròn độ cao thay đổi thế nào?
:::
