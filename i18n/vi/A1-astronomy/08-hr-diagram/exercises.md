---
title: Bài tập
source: content/A1-astronomy/08-hr-diagram/exercises.md
source_hash: "bb6c0d86"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $T_\mathrm{eff} = \qty{5772}{K}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \const{R_sun}$ và $M_{\mathrm{bol},\odot} = 4{,}74$ cho Mặt Trời, $k_\mathrm{B} = \const{k_B}$ và $\qty{1}{pc} = \qty{3.0857e16}{m}$, trừ khi bài tập cho giá trị khác.

## Màu và nhiệt độ

::: exercise exr:hrd-two-colours (Hai lần đọc nhiệt kế) {level=1 kind=computation}
Hai sao dãy chính có $B - V = 0{,}30$ và $B - V = 0{,}80$, không có bụi phía trước. (a) Sao nào nóng hơn? (b) Tìm nhiệt độ của mỗi sao từ @eq:hrd-ballesteros. (c) Chúng rơi vào những loại quang phổ nào trong bảng của @sec:hrd-spectral-classes?
:::

::: exercise exr:hrd-bv-limit (Vì sao B - V thất bại với các sao nóng nhất) {level=2 kind=data}
@fig:hrd-exr-bv cho $B - V$ của một vật đen theo nhiệt độ của nó. (a) Đọc $B - V$ ở $\qty{5772}{K}$, $\qty{30000}{K}$ và $\qty{100000}{K}$. (b) $B - V$ thay đổi bao nhiêu từ $\qty{30000}{K}$ đến $\qty{100000}{K}$? Bao nhiêu từ $\qty{5000}{K}$ đến $\qty{6000}{K}$? So sánh hai độ thay đổi với tỉ số nhiệt độ. (c) Dùng định luật Wien, @eq:spc-wien, giải thích vì sao đường cong thoải ra ở nhiệt độ cao.
:::

::: figure fig:hrd-exr-bv {fig=a1-08-exr-bv width=0.8}
Chỉ số màu $B - V$ của một vật đen qua các dải của @fig:tel-passbands theo nhiệt độ của nó, trên thang lôgarit tăng về bên phải (@exr:hrd-bv-limit). Đường nét đứt là giới hạn khi nhiệt độ tăng không giới hạn.
:::

::: exercise exr:hrd-bolometric (Toàn bộ ánh sáng của hai ngôi sao) {level=2 kind=computation}
Sao P là một sao nóng với $M_V = -2{,}0$ và $BC_V = -2{,}5$. Sao Q là một sao lùn lạnh với $M_V = 9{,}0$ và $BC_V = -1{,}2$. (a) Tìm $M_\mathrm{bol}$ và $L/L_\odot$ của mỗi sao từ @eq:hrd-bc và @eq:hrd-bol-luminosity. (b) Nếu dùng $M_V$ thay cho $M_\mathrm{bol}$, bạn sẽ tính sai $L$ của mỗi sao bao nhiêu lần?
:::

## Các loại quang phổ

::: exercise exr:hrd-four-spectra (Xếp bốn phổ) {level=1 kind=data}
@fig:hrd-exr-spectra cho phổ của bốn sao dãy chính, vẽ theo cùng cách với @fig:hrd-class-spectra. (a) Xếp bốn ngôi sao theo thứ tự từ nóng nhất đến lạnh nhất. (b) Cho mỗi sao một loại quang phổ, và nói bạn đã dùng những vạch nào.
:::

::: figure fig:hrd-exr-spectra {fig=a1-08-exr-spectra width=1}
Phổ nhìn thấy của bốn sao dãy chính, đánh số từ 1 đến 4, với cùng mô hình vạch như @fig:hrd-class-spectra (@exr:hrd-four-spectra). Nét vẽ càng rộng thì vạch càng mạnh. Các vạch không ghi tên.
:::

::: exercise exr:hrd-hot-hydrogen (Hiđrô trong một sao B) {level=2 kind=computation}
(a) Tìm thừa số $e^{-\Delta E / k_\mathrm{B} T}$ cho mức $n = 2$ của hiđrô, với $\Delta E = \qty{10.2}{eV}$, ở $\qty{20000}{K}$ và ở $\qty{9700}{K}$. (b) Theo đáp số của bạn, một sao B ở $\qty{20000}{K}$ phải có vạch Balmer mạnh hơn nhiều so với một sao A0. Vậy mà vạch của nó lại yếu hơn. Hãy giải thích vì sao.
:::

::: exercise exr:hrd-two-k0 (Một sao khổng lồ và một sao lùn loại K0) {level=2 kind=computation}
Hai ngôi sao đều thuộc loại K0, nên chúng có nhiệt độ gần như nhau và cùng hiệu chỉnh toàn phần. Sao khổng lồ có $M_V = 0{,}7$ và sao lùn có $M_V = 5{,}9$. (a) Độ trưng của sao khổng lồ lớn hơn bao nhiêu lần? (b) Bán kính của nó lớn hơn bao nhiêu lần? (c) Sao nào trong hai sao có vạch hẹp hơn, và vì sao?
:::

## Biểu đồ

::: exercise exr:hrd-five-stars (Năm ngôi sao trên biểu đồ) {level=2 kind=data}
@fig:hrd-exr-stars đánh dấu năm ngôi sao từ A đến E trên một biểu đồ HR. Nhiệt độ và độ trưng của chúng là: A $\qty{20000}{K}$ và $0{,}001\,L_\odot$, B $\qty{4000}{K}$ và $300\,L_\odot$, C $\qty{3500}{K}$ và $2 \times 10^5\,L_\odot$, D $\qty{6000}{K}$ và $1{,}2\,L_\odot$, E $\qty{3200}{K}$ và $0{,}005\,L_\odot$. (a) Gọi tên nhóm của biểu đồ mà mỗi sao thuộc về. (b) Tìm bán kính của mỗi sao từ @eq:hrd-radius. (c) Sao nào có bán kính gần bằng bán kính Mặt Trời? Sao nào sẽ vươn quá quỹ đạo của Trái Đất?
:::

::: figure fig:hrd-exr-stars {fig=a1-08-exr-stars width=0.8}
Một biểu đồ HR với năm ngôi sao đánh dấu từ A đến E và dãy chính của các sao lùn trung bình [@pecaut2013] (@exr:hrd-five-stars). Các trục là các trục của @fig:hrd-radius-lines, không có các đường cùng bán kính.
:::

::: exercise exr:hrd-how-far (Mắt nhìn thấy một ngôi sao xa đến đâu?) {level=2 kind=estimation}
Ở nơi trời tối, mắt thấy các sao tới khoảng $m_V = 6$. Bỏ qua bụi. (a) Mắt thấy được một sao lùn K5 với $M_V = 7{,}3$, Mặt Trời với $M_V = 4{,}81$, và Rigel với $M_V = -6{,}9$ tới khoảng cách nào? (b) Thể tích trong đó mắt thấy Rigel lớn hơn thể tích ứng với sao lùn K5 bao nhiêu lần? (c) Dùng (b) để giải thích hai nhóm của @fig:hrd-russell.
:::

::: exercise exr:hrd-equal-radius (Dọc một đường cùng bán kính) {level=2 kind=computation}
(a) Hai ngôi sao có cùng bán kính. Một sao có $T_\mathrm{eff} = \qty{3000}{K}$ và sao kia $\qty{12000}{K}$. Tìm tỉ số độ trưng của chúng. (b) Trên một biểu đồ $\log_{10} L$ theo $\log_{10} T_\mathrm{eff}$, hãy chứng tỏ từ @eq:str-luminosity-radius rằng mọi đường cùng bán kính có hệ số góc bằng 4. (c) Trong $\log_{10} L$, các đường $1\,R_\odot$ và $100\,R_\odot$ cách nhau bao xa?
:::

::: exercise exr:hrd-betelgeuse-angle (Góc nhìn của Betelgeuse) {level=3 kind=computation}
Betelgeuse có bán kính $764\,R_\odot$ và ở cách $\qty{168}{pc}$ [@joyce2020]. (a) Tìm góc mà đường kính của nó chắn trên bầu trời, theo giây cung. (b) Ở một nơi quan sát tốt, không khí làm các sao lấp lánh và nhoè ra cỡ 1 giây cung. Đĩa của Betelgeuse nhỏ hơn bao nhiêu lần? (c) Mặt Trời ở cùng khoảng cách sẽ chắn bao nhiêu giây cung?
:::

## Cân các ngôi sao

::: exercise exr:hrd-visual-binary (Một sao đôi nhìn chính diện) {level=2 kind=data}
@fig:hrd-exr-visual cho quỹ đạo của sao B quanh sao A trong một sao đôi thị giác có quỹ đạo nhìn chính diện. Các chấm đánh dấu sao B sau mỗi 5 năm. Thị sai của cặp sao là $\qty{0.100}{″}$. (a) Đọc trục lớn của elip trên lưới, và tìm bán trục lớn $a$ theo giây cung và theo đơn vị thiên văn. (b) Đọc chu kì. (c) Tìm tổng khối lượng từ @eq:hrd-third-law. (d) Sao A đi trên một elip nhỏ của riêng nó quanh khối tâm, với bán trục lớn $\qty{0.60}{″}$. Tìm khối lượng của mỗi sao. (e) Vì sao các chấm cách xa nhau ở gần sao A và sát nhau ở phía bên kia?
:::

::: figure fig:hrd-exr-visual {fig=a1-08-exr-visual width=0.8}
Quỹ đạo tương đối của sao B quanh sao A trong một sao đôi thị giác nhìn chính diện, với các độ lệch tính bằng giây cung (@exr:hrd-visual-binary). Các con số cho thời gian tính bằng năm sau chấm đầu tiên.
:::

::: exercise exr:hrd-tilted-orbit (Độ nghiêng của quỹ đạo) {level=2 kind=computation}
Sao đôi của @ex:hrd-sb-masses không có che khuất, nên ta không biết độ nghiêng $i$. (a) Với $i = \qty{60}{°}$, hãy tìm hai khối lượng từ @eq:hrd-sb-mass và @eq:hrd-mass-ratio. (b) Tỉ số khối lượng có phụ thuộc vào $i$ không? (c) Giải thích vì sao, khi không biết $i$, các đường cong vận tốc chỉ cho các cận dưới của khối lượng.
:::

::: exercise exr:hrd-eclipse-times (Hai bán kính từ bốn lần tiếp xúc) {level=2 kind=data}
@fig:hrd-exr-eclipse cho lần giảm sáng sâu của một sao đôi che khuất nhìn từ cạnh bên, bỏ qua sự tối ở rìa đĩa. Các đường cong vận tốc của cặp sao cho tốc độ tương đối $\qty{150}{km/s}$. (a) Đọc thời điểm của bốn lần tiếp xúc. (b) Tìm bán kính của hai sao từ @eq:hrd-eclipse-radii. (c) Trong lần giảm sáng này, sao nhỏ đi qua phía trước sao lớn, và ánh sáng giảm 0,30 ở đáy. Sao lớn đóng góp bao nhiêu phần ánh sáng của cặp sao?
:::

::: figure fig:hrd-exr-eclipse {fig=a1-08-exr-eclipse width=0.8}
Lần giảm sáng sâu của một sao đôi che khuất nhìn từ cạnh bên, tính theo phần của ánh sáng bên ngoài lần giảm sáng, theo thời gian tính bằng giờ (@exr:hrd-eclipse-times). Lưới có các đường cách nhau nửa giờ và 0,05 về ánh sáng.
:::

::: exercise exr:hrd-eclipse-chance (Một sao đôi che khuất thường đến mức nào) {level=3 kind=estimation}
Quỹ đạo của các sao đôi hướng theo các phương ngẫu nhiên. Với các quỹ đạo tròn bán kính $a$, hai sao che khuất nhau khi $\cos i < (R_1 + R_2)/a$, và $\cos i$ phân bố đều từ 0 đến 1. (a) Chứng tỏ rằng xác suất có che khuất là $(R_1 + R_2)/a$. (b) Tìm xác suất ấy cho sao đôi của @ex:hrd-sb-masses, với $a = 18{,}7\,R_\odot$. (c) Tìm nó cho Sirius, với $a = \qty{19.8}{au}$, $R_\mathrm{A} = 1{,}71\,R_\odot$ và $R_\mathrm{B} = 0{,}008\,R_\odot$, và $\qty{1}{au} = 215\,R_\odot$. (d) Giải thích vì sao phần lớn các sao đôi che khuất đã biết có chu kì vài ngày, không phải vài năm.
:::

## Khối lượng và độ trưng

::: exercise exr:hrd-sirius-relation (Sirius A so với hệ thức) {level=1 kind=computation}
Sirius A có khối lượng $2{,}063\,M_\odot$ (@ex:hrd-sirius-mass) và độ trưng $24{,}74\,L_\odot$ [@bond2017]. (a) Dự đoán độ trưng của nó từ đường thẳng khớp của @lab:hrd-mass-luminosity, $\log_{10}(L/L_\odot) = 0{,}074 + 3{,}857 \log_{10}(M/M_\odot)$. (b) Giá trị đo được lệch khỏi đường thẳng bao nhiêu, theo $\log_{10} L$? So sánh với độ tản $s = 0{,}161$ của bài thực hành.
:::

::: exercise exr:hrd-slopes (Độ uốn của hệ thức) {level=3 kind=data}
Dùng tệp `stars.csv` của bộ dữ liệu `eclipsing-binaries`, và giữ lại 180 sao dãy chính của @lab:hrd-mass-luminosity. (a) Khớp riêng hệ số góc $a$ cho các sao dưới $1{,}5\,M_\odot$, từ 1,5 đến $5\,M_\odot$, và trên $5\,M_\odot$, kèm độ bất định của mỗi hệ số góc. (b) Mô tả hệ thức bị uốn như thế nào. (c) Theo hệ số góc của nhóm nặng nhất, một ngôi sao $20\,M_\odot$ sáng hơn một ngôi sao $10\,M_\odot$ bao nhiêu lần? So sánh với thừa số mà $a = 3{,}86$ cho.
:::

## Thời gian sống và cụm sao

::: exercise exr:hrd-b-star-life (Cuộc đời của một sao B) {level=1 kind=computation}
Một sao B trên dãy chính có khối lượng $6\,M_\odot$. (a) Nhiên liệu và độ trưng của nó lớn hơn của Mặt Trời bao nhiêu lần, với $a = 3{,}5$? (b) Tìm thời gian sống trên dãy chính của nó từ @eq:hrd-lifetime. (c) Tua Rua có tuổi khoảng 110 triệu năm [@babusiaux2018]. Hãy so sánh, và cho biết các sao $6\,M_\odot$ của Tua Rua nên nằm ở đâu trên biểu đồ.
:::

::: exercise exr:hrd-mystery-cluster (Tuổi của một cụm sao) {level=2 kind=data}
@fig:hrd-exr-cluster cho biểu đồ HR của một cụm sao mở giả định, không có bụi phía trước. (a) Đọc cấp sao tuyệt đối $M_G$ tại điểm rẽ. (b) Làm theo các bước của @ex:hrd-cluster-age để tìm độ trưng, khối lượng và thời gian sống trên dãy chính của các sao tại điểm rẽ. Từ đó tìm tuổi của cụm. (c) Giả sử bạn đọc điểm rẽ mờ hơn thực tế 0,3 cấp sao. Tuổi thay đổi thế nào?
:::

::: figure fig:hrd-exr-cluster {fig=a1-08-exr-cluster width=0.8}
Biểu đồ HR của một cụm sao mở giả định, cấp sao tuyệt đối $M_G$ theo màu $G_\mathrm{BP} - G_\mathrm{RP}$ (@exr:hrd-mystery-cluster). Lưới có các đường cách nhau một cấp sao và nửa cấp sao về màu.
:::

::: exercise exr:hrd-globular (Một điểm rẽ già) {level=2 kind=computation}
Các sao tại điểm rẽ của một cụm sao cầu có khối lượng $0{,}9\,M_\odot$. (a) Tìm tuổi của cụm từ @eq:hrd-lifetime. (b) So sánh nó với tuổi của Vũ trụ, 13,8 tỉ năm [@planck2020]. (c) Gần $1\,M_\odot$, @eq:hrd-lifetime chính xác tới khoảng 15 phần trăm. Điều đó cho phép khoảng tuổi nào, và khoảng ấy nói gì về quy tắc?
:::

## Bài thực hành

::: exercise exr:hrd-faint-source (Một nguồn nằm giữa các nhóm) {level=1 kind=computation sim=hrdiagram}
Một nguồn của Gaia DR3 có $G = 19{,}50$, $\varpi = 12{,}5$ mas, $\sigma_\varpi = 1{,}0$ mas và $G_\mathrm{BP} - G_\mathrm{RP} = 2{,}23$. (a) Tìm $M_G$ và $\sigma_{M_G}$ từ @eq:hrd-gaia-mg và @eq:hrd-gaia-error. (b) Nó có qua được phép cắt của @lab:hrd-gaia không, và các ranh giới của bài thực hành xếp nó vào nhóm nào? (c) Sao lùn M2 V trung bình có cùng màu và $M_G = 9{,}29$ [@pecaut2013]. Tìm xem nguồn nằm dưới sao đó bao nhiêu lần $\sigma_{M_G}$, và nói điều đó gợi ý gì.
:::

::: exercise exr:hrd-cut-shares (Tỉ lệ sao lùn trắng) {level=2 kind=data sim=hrdiagram}
Dùng bảng các phép cắt trong @lab:hrd-gaia. (a) Tìm tỉ lệ sao lùn trắng trong số các sao được giữ ở mỗi phép cắt trong năm phép cắt. (b) Từ phép cắt 5 phần trăm đến phép cắt 10 phần trăm, tìm số sao được thêm vào. Tìm tỉ lệ của chúng rơi xuống dưới đường của các sao lùn trắng. (c) Chạy chương trình `hrdiagram` với `-cut 0.075` và với `-cut 0.08`. Tìm tỉ lệ ở mỗi phép cắt, và so sánh với 5 đến 6 phần trăm của @fig:hrd-gaia-100pc.
:::

::: exercise exr:hrd-hyades-depth (Mỗi ngôi sao cần thị sai riêng) {level=2 kind=estimation}
Cụm Hyades ở cách $\qty{47.15}{pc}$ và trải ra theo chiều sâu $\qty{5.4}{pc}$ về mỗi phía, @lab:dst-hyades. (a) Giả sử bạn gán cho mọi thành viên khoảng cách của cụm. Tìm độ trải của $M_G$ mà chiều sâu gây ra, từ @eq:hrd-gaia-error với $\sigma_d/d$ thay cho $\sigma_\varpi/\varpi$. (b) So sánh nó với độ trải khoảng 0,16 mag về mỗi phía trong @lab:hrd-gaia. (c) Một cặp hai sao giống nhau mà Gaia thấy như một nguồn nằm cách các sao đơn cùng màu 0,75 mag. Nói xem nó nằm ở phía nào của dải, và tìm những cặp như vậy trong @fig:hrd-lab-hyades.
:::
