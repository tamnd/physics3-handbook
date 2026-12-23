---
title: Bài tập
source: content/A1-astronomy/11-galaxies-and-hubble-law/exercises.md
source_hash: "e7d12411"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $\qty{1}{pc} = 3{,}2616$ năm ánh sáng và bỏ qua độ tắt sáng do bụi, trừ khi bài tập nói khác. Dùng @eq:hub-period-luminosity làm định luật của các sao Cepheid.

## Những vũ trụ đảo

::: exercise exr:hub-light-time (Ánh sáng cũ) {level=1 kind=computation}
(a) Ánh sáng mà bạn thấy từ M31, ở cách $\qty{783}{kpc}$, đã rời nó cách đây bao nhiêu năm? (b) Trả lời câu hỏi tương tự cho Đám Mây Magellan Lớn, ở cách $\qty{51}{kpc}$ [@mcconnachie2012].
:::

::: exercise exr:hub-old-distances (Ba khoảng cách đến Andromeda) {level=1 kind=computation}
Năm 1922, Öpik đặt M31 ở $\qty{450}{kpc}$, và năm 1929, Hubble đặt nó ở $\qty{275}{kpc}$; giá trị ngày nay là $\qty{783}{kpc}$. (a) Mỗi người tìm được bao nhiêu phần của khoảng cách ngày nay? (b) Ngân Hà của Shapley rộng $\qty{60}{kpc}$. M31 ở cách bao nhiêu lần đường kính ấy, theo khoảng cách của Hubble và theo khoảng cách ngày nay?
:::

::: exercise exr:hub-nebula-size (Kích thước của một tinh vân xoắn ốc) {level=2 kind=computation}
Một tinh vân xoắn ốc trải trên $\qty{3}{°}$ trong một tấm ảnh phơi sáng lâu. (a) Tìm đường kính của nó nếu nó ở cách $\qty{10}{kpc}$, trong Ngân Hà của Shapley, ở $\qty{275}{kpc}$ của Hubble và ở $\qty{783}{kpc}$. (b) So sánh mỗi giá trị với hai Ngân Hà ở @fig:hub-debate. Những khoảng cách nào làm tinh vân xoắn ốc thành một thiên hà giống thiên hà của ta?
:::

::: exercise exr:hub-novae (Sao mới ở ba khoảng cách) {level=2 kind=computation}
Các sao mới của M31 đạt cực đại gần $m = 16{,}5$ [@hubble1929m31, p. 103]. Tìm cấp sao tuyệt đối lúc cực đại của chúng trong ba trường hợp. (a) M31 ở cách $\qty{20}{kpc}$, trong Ngân Hà của Shapley. (b) M31 có môđun khoảng cách 22,2 của Hubble. (c) M31 ở cách $\qty{783}{kpc}$ như ngày nay. (d) Lúc cực đại, một sao mới ở (c) sáng hơn một sao mới ở (a) bao nhiêu lần? Vì sao các sao mới không thể giải quyết cuộc tranh luận?
:::

::: exercise exr:hub-triangulum (Bạn có thấy M33 không?) {level=2 kind=computation}
Thiên hà xoắn ốc M33, trong chòm Tam Giác, có $M_V = -18{,}8$ và ở cách $\qty{809}{kpc}$ [@mcconnachie2012]. (a) Tìm cấp sao biểu kiến $m_V$ của nó. (b) Ở nơi tối trời, mắt thấy được các sao đến chừng cấp 6. Bạn có thấy M33 ở đó không? Vì sao nó khó thấy hơn nhiều so với một ngôi sao cùng cấp sao?
:::

## Định luật Leavitt

::: exercise exr:hub-leavitt-read (Đọc đường thẳng của Leavitt) {level=1 kind=data}
@fig:hub-exr-leavitt vẽ 25 sao của Leavitt ở ánh sáng trung bình cùng đường khớp. (a) Đọc cấp sao trung bình của một sao Cepheid chu kì 10 ngày. (b) Một sao Cepheid trong cùng đám mây có cấp sao trung bình 13,0. Đọc chu kì của nó. (c) Các sao Cepheid chu kì 3 ngày và 30 ngày chênh nhau bao nhiêu cấp sao, và tỉ số thông lượng của chúng là bao nhiêu?
:::

::: figure fig:hub-exr-leavitt {fig=a1-11-exr-leavitt width=0.8}
25 sao Cepheid của Leavitt trong Đám Mây Magellan Nhỏ ở ánh sáng trung bình [@leavitt1912], theo $\log_{10}(P/\qty{1}{d})$, sáng hơn ở phía trên. Ánh sáng trung bình là trung bình của cấp sao lúc cực đại và lúc cực tiểu. Các đường lưới cách nhau 0,1 theo $\log_{10} P$ và 0,2 theo cấp sao. Đường thẳng là đường khớp của @lab:hub-leavitt (@exr:hub-leavitt-read).
:::

::: exercise exr:hub-trial-period (Chu kì đúng) {level=2 kind=data}
@fig:hub-exr-period gấp 52 cấp sao Gaia của Z Lac, đo trong 992 ngày, theo ba chu kì thử. (a) Ô nào cho một đường cong trơn? (b) Với mỗi chu kì trong ba chu kì, bao nhiêu chu trình nằm gọn trong 992 ngày? (c) Với mỗi chu kì sai, các điểm cuối lệch so với các điểm đầu bao nhiêu phần của một chu trình, so với chu kì đúng? Dùng câu trả lời để giải thích các ô.
:::

::: figure fig:hub-exr-period {fig=a1-11-exr-period width=1}
52 cấp sao Gaia DR3 của Z Lacertae trong dải $G$ [@vallenari2023], sáng hơn ở phía trên. Chúng được gấp theo các chu kì thử (a) 10,80 ngày, (b) 10,97 ngày và (c) 10,886 ngày (@exr:hub-trial-period).
:::

::: exercise exr:hub-far-cepheid (Sao Cepheid trong một thiên hà xa) {level=2 kind=computation}
Một sao Cepheid trong một thiên hà có chu kì 30 ngày và cấp sao trung bình $m_V = 20{,}0$. (a) Tìm cấp sao tuyệt đối và khoảng cách đến sao. (b) Các sao Cepheid thật tản quanh định luật 0,32 cấp sao. Khoảng cách thật có lẽ nằm giữa những khoảng cách nào?
:::

::: exercise exr:hub-many-cepheids (Nhiều sao Cepheid tốt hơn một) {level=3 kind=estimation}
(a) Sai số 0,1 cấp sao trong môđun khoảng cách làm khoảng cách thay đổi bao nhiêu lần? (b) Một sao Cepheid cho môđun khoảng cách với độ tản 0,32 cấp sao. Trung bình của $N$ sao Cepheid trong cùng một thiên hà có độ tản $0{,}32/\sqrt{N}$. Bao nhiêu sao Cepheid cho môđun chính xác đến 0,1 cấp sao? Đến 0,05? (c) Những sai số nào không giảm khi $N$ lớn hơn?
:::

::: exercise exr:hub-pulsation-radius (Một ngôi sao lớn hơn) {level=3 kind=computation}
Hai sao Cepheid có cùng khối lượng, và sao thứ hai có bán kính gấp đôi sao thứ nhất. (a) Theo @eq:hub-pulsation, chu kì của nó dài hơn bao nhiêu lần? (b) Ở cùng nhiệt độ, nó sáng hơn bao nhiêu cấp sao? (c) Với chu kì ở (a), @eq:hub-period-luminosity cho nó sáng hơn bao nhiêu cấp sao? Vì sao (b) và (c) có thể khác nhau?
:::

## Vườn bách thú thiên hà

::: exercise exr:hub-scale-model (Nhóm Địa phương trong một căn phòng) {level=1 kind=computation}
Dựng mô hình Nhóm Địa phương với Mặt Trời ở một bức tường và M31 cách đó $\qty{1}{m}$. Dùng các khoảng cách ở @fig:hub-exr-local. (a) Hai Đám Mây Magellan, M33 và NGC 300 nằm ở đâu? (b) Trong mô hình này, một thiên hà rộng $\qty{30}{kpc}$ rộng bao nhiêu?
:::

::: figure fig:hub-exr-local {fig=a1-11-exr-local width=1}
Khoảng cách từ Mặt Trời đến bảy thiên hà, tính bằng kiloparsec trên thang lôgarit [@mcconnachie2012] (@exr:hub-scale-model).
:::

::: exercise exr:hub-ellipticity (Phân loại theo hình dạng) {level=1 kind=computation}
Ba thiên hà elip có ảnh với các trục (a) 6 và 3, (b) 4 và 4 và (c) 5 và 2, cùng đơn vị. Cho biết lớp của mỗi thiên hà theo @eq:hub-ellipticity. (d) Thiên hà ở (b) có thể dẹt không?
:::
