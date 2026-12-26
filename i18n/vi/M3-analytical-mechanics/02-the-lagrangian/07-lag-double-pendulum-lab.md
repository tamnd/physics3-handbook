---
title: "Thực hành: con lắc kép bằng hai cái thước"
source: content/M3-analytical-mechanics/02-the-lagrangian/07-lag-double-pendulum-lab.md
source_hash: "f36f28bb"
translator: agent:m1ch12
reviewed_by: ""
---

@sec:lag-worked-systems đưa ra hai khẳng định về các thước ở phần mở đầu, và một chiếc điện thoại có thể kiểm tra cả hai. Dao động nhỏ là tổng của hai mode, với chu kì \qty{1.28}{s} và \qty{0.479}{s} cho thước dài \qty{30}{cm}. Dao động lớn từ hai điểm xuất phát gần như giống nhau trùng nhau trong một giây rồi tách ra. Trong bài thực hành này, bạn làm con lắc, quay phim nó ở 240 khung hình một giây và theo dõi nó. Một món đồ chơi bằng gỗ và bu lông bám sát các phương trình đến mức nào? @fig:lag-lab-setup cho thấy cách bố trí.

::: figure fig:lag-lab-setup {fig=m3-02-lab-setup width=1}
Cách bố trí. (a) Như điện thoại nhìn thấy: một cán chổi gác lên lưng hai chiếc ghế, dán băng dính cố định. Một bu lông xuyên qua cán chổi mang thước trên qua một ổ bi, và bu lông thứ hai mang thước dưới. Các chấm băng dính đánh dấu bu lông trên cùng O, khớp B và đầu dưới E. (b) Nhìn từ trên xuống: điện thoại quay từ phía trước, cách khoảng \qty{1.5}{m}, vuông góc với mặt phẳng dao động.
:::

## Những gì mô hình bỏ qua

Các thước của @ex:lag-rulers quay quanh hai đầu của chúng và không có gì ở khớp. Thước của bạn thì không thể như vậy. Một cái lỗ cần có gỗ bao quanh, nên các lỗ nằm cách hai đầu khoảng \qty{10}{mm}. Các trục quay cách nhau \qty{0.280}{m} trên những cái thước dài \qty{0.300}{m}. Bu lông, các đai ốc, một ống đệm và ổ bi ở khớp thêm một khối lượng $m_\mathrm{j}$ ở đó. Ổ bi ở bu lông trên cùng nằm trên trục quay và hầu như không thêm gì. Cả hai thay đổi này chỉ làm khác đi các con số trong $\mathcal{L}$, không thay đổi phương pháp.

Với các trục quay cách nhau $d$ trên thước dài $l$, và khối lượng $m_\mathrm{j}$ ở khớp, hàm Lagrange của @eq:lag-rulers-lagrangian trở thành
$$ \mathcal{L} = \tfrac12\Bigl(\tfrac{1}{12}ml^2 + \tfrac14 md^2 + (m + m_\mathrm{j})\,d^2\Bigr)\dot\theta_1^2 + \tfrac12\Bigl(\tfrac{1}{12}ml^2 + \tfrac14 md^2\Bigr)\dot\theta_2^2 + \tfrac12 md^2\cos\Delta\,\dot\theta_1\dot\theta_2 + \bigl(\tfrac32 m + m_\mathrm{j}\bigr)gd\cos\theta_1 + \tfrac12 mgd\cos\theta_2 . $$
Với $d = l$ và $m_\mathrm{j} = 0$, nó lại là @eq:lag-rulers-lagrangian. Các dao động nhỏ được tìm như trong @ex:lag-ruler-modes, với các ma trận này thay cho các ma trận cũ.

::: lab lab:lag-double-pendulum (Con lắc kép bằng hai cái thước) {kind=home kit=extras}
*Mục tiêu.* Đo chu kì của hai mode chuẩn của một con lắc kép bằng thước, và so sánh chúng với mô hình Lagrange. Sau đó thả nó từ một góc lớn hai lần, và xem hai lần chạy đi cùng nhau được bao lâu.

*Dụng cụ.* Hai cái thước gỗ \qty{30}{cm} cùng loại. Hai ổ bi 625, với lỗ trong \qty{5}{mm} và đường kính ngoài \qty{16}{mm}. Một bu lông M5 dài \qty{60}{mm} và một cái dài \qty{30}{mm}, hai đai ốc M5 và hai đai ốc khóa M5. Bốn vòng chêm mỏng cho M5, rộng không quá \qty{8}{mm}, và hai ống đệm nhựa nylon cho M5, dài \qty{8}{mm} và \qty{6}{mm}. Một máy khoan với mũi khoan gỗ \qty{5}{mm} và \qty{12}{mm}, và keo epoxy hai thành phần. Một cán chổi và hai chiếc ghế vững, cùng băng dính chắc. Một cân bỏ túi đọc tới \qty{0.1}{g}. Kính bảo hộ. Một điện thoại quay chậm được ở 240 khung hình một giây, và một giá đỡ cho nó. Một máy tính có Tracker, phần mềm phân tích video miễn phí. Băng dính màu để đánh dấu.

*Các bước.*

1. Trên đường giữa của thước trên, khoan một lỗ \qty{12}{mm} cách đầu trên \qty{10}{mm} và một lỗ \qty{5}{mm} cách đầu dưới \qty{10}{mm}. Khoan một lỗ \qty{12}{mm} cách một đầu của thước dưới \qty{10}{mm}.
2. Cân từng cái thước. Cân chung các bộ phận của khớp: bu lông ngắn, hai đai ốc khóa, ống đệm \qty{6}{mm}, hai vòng chêm và một ổ bi. Đo chiều dài một cái thước và khoảng cách giữa hai lỗ của thước trên.
3. Luồn bu lông dài qua một vòng chêm, một ổ bi và vòng chêm thứ hai, rồi vặn một đai ốc vào. Lúc này bu lông chỉ chạm vào vòng trong của ổ bi.
4. Chỉ phết keo epoxy lên vòng ngoài của ổ bi, và giữ cho keo không dính vào vòng trong và các nắp chắn. Đặt ổ bi lên mặt trước của thước trên, với bu lông ở giữa lỗ trên và đai ốc nằm trong lỗ. Chờ keo khô.
5. Dán ổ bi thứ hai theo cách tương tự lên mặt sau của thước dưới, trùng với lỗ của nó, căn giữa bằng bu lông ngắn, hai vòng chêm và một đai ốc. Tháo bu lông ngắn ra khi keo đã khô.
6. Khoan xuyên ngang giữa cán chổi bằng mũi \qty{5}{mm}. Siết đai ốc của bu lông dài lên vòng trong. Luồn bu lông qua ống đệm \qty{8}{mm} và cán chổi, rồi siết đai ốc thứ hai ở phía sau. Bu lông chìa ra nằm ngang, và ống đệm giữ cho thước không chạm cán chổi.
7. Đặt cán chổi ngang qua lưng hai chiếc ghế, cách nhau khoảng \qty{1.3}{m}, và dán băng dính giữ chặt ở cả hai đầu.
8. Luồn bu lông ngắn từ phía sau qua lỗ dưới của thước trên, và siết một đai ốc khóa ở phía trước. Thêm ống đệm \qty{6}{mm} và một vòng chêm, rồi đến ổ bi của thước dưới, một vòng chêm và đai ốc khóa thứ hai, siết chặt lên vòng trong.
9. Quấn băng dính quanh đầu của cả hai bu lông. Từ từ quay mỗi thước bằng tay trọn một vòng. Khi con lắc gập lên, thước dưới đi qua phía trước đầu bu lông trên cùng, được ống đệm \qty{6}{mm} giữ cách ra. Không được có gì chạm nhau.
10. Dán các chấm băng dính lên đầu bu lông trên cùng, lên đầu đã quấn băng dính của bu lông khớp và lên đầu dưới của thước dưới. Đặt điện thoại vuông góc với mặt phẳng dao động, phía trước khoảng \qty{1.5}{m}, phía sau là một bức tường trơn.
11. Mode chậm: giữ thước trên ở khoảng $6^\circ$ và thước dưới ở khoảng $9^\circ$, đúng dạng của mode chậm, rồi thả ra. Quay phim trong \qty{20}{s}. Lặp lại ba lần.
12. Mode nhanh: giữ thước trên ở khoảng $4^\circ$ về một phía và thước dưới ở khoảng $10^\circ$ về phía kia, rồi thả ra. Quay phim trong \qty{5}{s}. Lặp lại ba lần.
13. Dao động lớn: đeo kính bảo hộ. Giữ đầu dưới sao cho hai thước tạo thành một đường thẳng cao hơn mức bu lông trên cùng $30^\circ$, rồi thả ra. Quay phim trong \qty{5}{s}. Lặp lại một lần, càng giống lần trước càng tốt.

::: safety
Không bao giờ treo con lắc vào đèn trần, thanh treo rèm hay giá sách. Không đứng lên ghế; nếu ghế dễ lật, hãy chất sách lên ghế để giữ. Trong dao động lớn, đầu dưới đạt tới khoảng \qty{8}{m/s}. Hãy đeo kính bảo hộ, giữ mặt và tay ra khỏi mặt phẳng dao động sau khi thả, và giữ những người khác tránh xa.
:::
:::

## Góc từ video

Tracker cho tọa độ $(x, y)$ của mỗi dấu trong mỗi khung hình, với $y$ hướng lên. Với bu lông trên cùng ở $O$, khớp ở $B$ và đầu dưới ở $E$, các góc so với phương thẳng đứng hướng xuống là

$$
\tan\theta_1 = \frac{x_B - x_O}{y_O - y_B} , \qquad \tan\theta_2 = \frac{x_E - x_B}{y_B - y_E} .
$$ {#eq:lag-lab-angles}

Hãy dùng hàm hai đối số `atan2` của bảng tính hoặc của chính Tracker, để các góc lớn hơn $90^\circ$ ra đúng. Các góc không cần thang đo trong ảnh, vì chúng là tỉ số của các độ dài. Thời gian thì cần đúng tốc độ khung hình. Nhiều điện thoại lưu video quay chậm thành một video phát ở 30 khung hình một giây, nên hãy tự đặt Tracker về 240.

Để đo chu kì của một mode, hãy đếm số khung hình giữa các lần đi qua phương thẳng đứng. Một dao động là một lượt đi và về, từ một lần đi qua đến lần đi qua kế tiếp theo cùng chiều. Ở mode chậm, đếm mười dao động của thước dưới. Ở mode nhanh, thước dưới quay ngược với thước trên, nên hãy đếm năm dao động của hiệu $\theta_2 - \theta_1$. Mode chậm làm hiệu này thay đổi ít hơn nhiều.

## Số đọc

*Số đọc mô phỏng.* Các số dưới đây là số đọc mô phỏng, không phải đo thật. Chúng được lấy từ mô hình của mục này có ma sát ở chốt, làm tròn đến số nguyên khung hình. Hãy tự làm một lần chạy và dùng số đọc của chính bạn.

Mỗi thước có $m = \qty{26}{g}$ và $l = \qty{0.300}{m}$, các trục quay cách nhau $d = \qty{0.280}{m}$, và khớp có $m_\mathrm{j} = \qty{13}{g}$.

| lần chạy | mode | số dao động | số khung hình | thời gian (s) | chu kì (s) |
| --- | --- | --- | --- | --- | --- |
| 1 | chậm | 10 | 2930 | 12,208 | 1,2208 |
| 2 | chậm | 10 | 2928 | 12,200 | 1,2200 |
| 3 | chậm | 10 | 2933 | 12,221 | 1,2221 |
| 4 | nhanh | 5 | 695 | 2,896 | 0,5792 |
| 5 | nhanh | 5 | 697 | 2,904 | 0,5808 |
| 6 | nhanh | 5 | 693 | 2,888 | 0,5775 |

Các giá trị trung bình là $T_1 = \qty{1.221}{s}$ và $T_2 = \qty{0.579}{s}$. Bây giờ hãy so sánh chúng với ba mô hình chi tiết dần.

| mô hình | $T_1$ (s) | $T_2$ (s) |
| --- | --- | --- |
| thước lí tưởng, @ex:lag-ruler-modes | 1,284 | 0,479 |
| lỗ cách hai đầu \qty{10}{mm} | 1,247 | 0,484 |
| lỗ lùi vào, và khớp \qty{13}{g} | 1,220 | 0,575 |

Các thước lí tưởng cho chu kì chậm dài quá 5 phần trăm và chu kì nhanh ngắn quá 17 phần trăm. Dời các lỗ vào trong làm $T_1$ ngắn đi và $T_2$ dài ra một chút. Khối lượng ở khớp mới là điều quan trọng với mode nhanh: nó làm $T_2$ dài thêm gần một phần năm. Với cả hai hiệu chỉnh, mô hình khớp với số đọc tới 0,1 phần trăm ở $T_1$ và 0,7 phần trăm ở $T_2$. Hàm Lagrange nhận hai hiệu chỉnh này dưới dạng hai số hạng mới, không cần lực nào ở khớp nào.

Mode nhanh còn tắt trong vài giây, trong khi mode chậm dao động tiếp hàng phút, đúng như @ex:lag-bolt-friction dự đoán. Đó là lí do các lần chạy nhanh chỉ đếm năm dao động. @fig:lag-lab-angles (a) cho thấy những giây đầu của lần chạy 1 so với mô hình.

::: figure fig:lag-lab-angles {fig=m3-02-lab-angles width=1}
Số đọc mô phỏng, không phải đo thật. (a) Các góc $\theta_1$ và $\theta_2$ trong lần chạy 1, cứ tám khung hình lấy một (các chấm). Các đường cong là mô hình có lỗ lùi vào và khớp \qty{13}{g}. (b) Hai lần chạy lớn từ đường thẳng cao hơn mức ngang $30^\circ$, $\theta_1 = \theta_2 = 120^\circ$, lúc đầu khác nhau $1^\circ$ ở thước dưới. Góc $\theta_2$ theo thời gian: hai lần chạy trùng nhau khoảng một giây, và tách ra sau một giây rưỡi. Góc được đếm qua cả các vòng quay: mỗi lần thước dưới quay qua đỉnh, góc tăng hoặc giảm $360^\circ$.
:::

## Dao động lớn

Hai lần chạy lớn của @fig:lag-lab-angles (b) không thể bắt đầu giống hệt nhau, vì tay bạn chỉ giữ được thước chính xác đến khoảng một độ. Trong giây đầu tiên chúng trùng nhau, và mô hình bám theo cả hai. Sau khoảng \qty{1.5}{s} chúng khác nhau hơn $10^\circ$, và chẳng bao lâu chúng không còn gì chung. Một điểm xuất phát ở $90^\circ$, như trong @fig:lag-parting, có thể giữ đều đặn lâu hơn khi có khối lượng ở khớp, nên bài thực hành này bắt đầu cao hơn.

Việc so sánh với mô hình chỉ công bằng trong giây đầu tiên. Sau đó, mô hình cần điểm xuất phát chính xác đến một phần nhỏ của độ, và không bàn tay nào làm được như vậy. Các phương trình vẫn đúng; cái không đạt là hiểu biết về điểm xuất phát.

## Độ bất định

Số khung hình được đếm chính xác đến khoảng hai, trên 2930 với mode chậm và 695 với mode nhanh. Đó là 0,07 và 0,3 phần trăm. Cân bỏ túi đọc tới \qty{0.1}{g}, nên $m_\mathrm{j}$ chính xác đến 1 phần trăm và $m$ đến 0,4 phần trăm. Gộp lại, chúng làm chu kì $T_2$ của mô hình xê dịch khoảng 0,1 phần trăm. Một cân nhà bếp đọc tới \qty{1}{g} sẽ để lại 8 phần trăm ở $m_\mathrm{j}$, và gần 1 phần trăm ở $T_2$. Khoảng cách giữa các trục quay chính xác đến \qty{1}{mm} trên \qty{280}{mm}, ứng với 0,15 phần trăm ở $T_1$. Dao động có biên độ hữu hạn làm các chu kì dài hơn so với mô hình góc nhỏ. Các lần chạy chậm dài thêm khoảng 0,1 phần trăm. Các lần chạy nhanh dài thêm 1,4 phần trăm lúc đầu, khi thước dưới quay $14^\circ$ so với thước trên. Chúng dài thêm ít hơn khi dao động tắt dần. Điều đó giải thích 0,7 phần trăm ở $T_2$. Mô hình lí tưởng nằm xa ngoài mọi giới hạn này.

::: check chk:lag-lab
1. Vì sao các góc từ Tracker không cần thang đo, còn các chu kì lại cần đúng tốc độ khung hình?
2. Một cân nhà bếp cho khớp nặng \qty{13}{g}, nhưng thực ra nó nặng \qty{15}{g}. Chu kì nào trong hai chu kì của mô hình thay đổi nhiều hơn, và theo chiều nào?
3. Vì sao bài thực hành đo mode nhanh bằng $\theta_2 - \theta_1$ chứ không bằng riêng $\theta_2$?
:::
