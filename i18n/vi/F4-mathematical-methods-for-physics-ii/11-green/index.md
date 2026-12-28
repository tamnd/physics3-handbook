---
title: Hàm Green
source: content/F4-mathematical-methods-for-physics-ii/11-green/index.md
source_hash: "7445334a"
translator: agent
reviewed_by: ""
---

Căng một sợi dây đàn hồi giữa hai cái cột rồi treo lên đó một túi xu nhỏ. Sợi dây không cong thành một đường cong. Nó gập thành hai đoạn thẳng gặp nhau tại túi, như một hình lều lộn ngược. Treo thêm túi thứ hai, sợi dây có một dáng mới, gãy góc dưới mỗi túi. Dáng ấy là tổng của hai hình lều, mỗi hình vẽ như thể túi của nó là túi duy nhất (@fig:grn-opening). Vì sao chỉ một dáng, hình lều, lại chứa lời giải cho hai túi, mười túi, hay cho một tải trải dọc cả sợi dây?

::: figure fig:grn-opening {fig=f4-11-opening width=1}
Một sợi dây đàn hồi dài \qty{1.20}{m}, căng với lực \qty{6.0}{N}, dưới các túi \qty{50}{g}; độ võng được vẽ sâu gấp mười lần thực tế. (a) Một túi ở \qty{30}{cm}, tức một phần tư chiều dài: hai đoạn thẳng gặp nhau tại túi, thấp xuống \qty{18.4}{mm}. (b) Hai túi ở \qty{30}{cm} và \qty{80}{cm} (màu nhấn): thấp xuống \qty{26.6}{mm} và \qty{30.0}{mm}. Hình lều của riêng từng túi (nét đứt) cộng lại đúng bằng dáng ấy tại mọi điểm.
:::

Câu trả lời là sợi dây tuyến tính. Khi độ võng nhỏ, dáng dưới hai tải là tổng các dáng dưới từng tải, nên dáng dưới một tải bất kì là một tổng các hình lều. Hình lều ứng với một tải đơn vị đặt tại một điểm là hàm Green của sợi dây. Cũng ý ấy cho thế của một phân bố điện tích bất kì dưới dạng tổng các số hạng $1/r$, cho dao động của một con lắc lò xo dưới một lực bất kì dưới dạng tổng các dao động tắt dần, và ở nửa sau của chương, cho sự lan của nhiệt và đường đi của một chớp sáng.

Trước hết chương này tìm hình lều từ các lực tại túi, rồi từ đó dựng dáng của dây dưới một tải bất kì (@sec:grn-string). Sau đó nó dựng hàm Green của một phương trình tuyến tính cấp hai bất kì từ hai nghiệm và một bước nhảy, và chỉ ra rằng đáp ứng tại một điểm với tải đặt ở điểm khác không đổi khi hai điểm đổi chỗ cho nhau (@sec:grn-construction). Với một dao động tử, cũng cách làm ấy, nhưng hai điều kiện đều đặt ở lúc đầu, cho một đáp ứng không bao giờ đến trước cú đẩy (@sec:grn-oscillator). Trong không gian, hàm Green của phương trình Poisson là $1/(4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert)$, và gần một mặt phẳng nối đất thì cần thêm một điện tích ảnh (@sec:grn-poisson). Một cú chạm nhiệt lan ra theo nhân của Chương 6, bật lên đúng lúc chạm, còn tiếng của một quả bóng nổ thì nằm yên trên mép nón ánh sáng của nó (@sec:grn-heat-wave). Các mode của sợi dây cho lại hình lều dưới dạng một tổng, và cho cộng hưởng dưới dạng một cực điểm của tổng ấy (@sec:grn-modes). Trong bài thí nghiệm, bạn tìm lực căng của một sợi dây từ một độ võng, rồi kiểm tra các hình lều, tổng của chúng và tính thuận nghịch với nó (@sec:grn-cord-lab). Chương kết thúc bằng những lỗi hay gặp (@sec:grn-misconceptions).

Math 3.0 cho các chứng minh. Hàm Green của phương trình vi phân thường có trong math3:N4, của phương trình đạo hàm riêng trong math3:N9; còn hàm delta mà chúng dựa vào có trong math3:N7. Ở đây mỗi hàm Green kết thúc bằng một độ võng, một nhiệt độ, một thời gian hay một lực mà bạn đo được.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm dáng của một sợi dây dưới một tải điểm, và dựng dáng của nó dưới một tải bất kì bằng phép chồng chất;
- dựng hàm Green của một phương trình tuyến tính cấp hai có điều kiện ở hai đầu, từ hai nghiệm của nó và bước nhảy của độ dốc, và dùng tính đối xứng của nó như tính thuận nghịch;
- dùng hàm Green nhân quả của dao động tử tắt dần cho một lực có dạng bất kì;
- dùng $1/(4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert)$ cho phương trình Poisson, và một điện tích ảnh cho mặt phẳng nối đất;
- viết nhân nhiệt và hàm Green trễ của phương trình sóng, và giải thích vì sao tín hiệu truyền đi với tốc độ $c$;
- khai triển một hàm Green theo các mode, và đo một sợi dây dưới một tải và dưới hai tải.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên năm công cụ đã học. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần mà câu đó chỉ ra.

::: check chk:grn-ready
1. Tính $\int_{-\infty}^{\infty}(x^2 + 1)\,\delta(x - 2)\,\mathrm{d}x$ và $\int_0^1 x\,\delta(x - 2)\,\mathrm{d}x$. (Chương 4, Các quy tắc của hàm delta)
2. Một vật \qty{0.50}{kg} gắn vào lò xo, với $\omega_0 = \qty{20}{rad/s}$ và không có lực cản, đang đứng yên thì nhận cú hích \qty{0.10}{N s}. Tìm chuyển động của nó sau cú hích và độ lệch lớn nhất của nó. (Chương 4, Đáp ứng xung)
3. Chứng minh rằng $\nabla^2(1/r) = 0$ khi $r \ne 0$. Tại $r = 0$, @eq:dlt-laplacian thêm vào điều gì? (Chương 4, Nguồn điểm)
4. Một sợi dây tuân theo phương trình sóng @eq:pde-wave. Một dáng không đổi theo thời gian phải thỏa mãn phương trình nào? Những dáng nào là nghiệm của nó? (Chương 6, Sóng)
5. Đưa $u'' - m^2u = 0$ về dạng @eq:stl-form, và chỉ ra $p$ và $q$. Chứng minh rằng cả $\sinh mx$ và $\sinh m(L - x)$ đều là nghiệm. (Chương 8, Một dạng cho nhiều bài toán)
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi ra câu trả lời của bạn cho câu hỏi sau về @fig:grn-predict. Một túi treo trên sợi dây tại A, ở một phần tư chiều dài, và một cây thước cho biết điểm giữa B hạ xuống bao nhiêu. Bây giờ chuyển túi sang B và đặt thước ở A. A hạ xuống nhiều hơn B lúc nãy, ít hơn, hay bằng? @exr:grn-predict-check trả lời câu này bằng số.

::: figure fig:grn-predict {fig=f4-11-predict width=0.8}
Sợi dây của @fig:grn-opening, với điểm A ở một phần tư chiều dài và điểm B ở chính giữa. (a) Túi treo tại A, và đọc độ võng tại B. (b) Túi treo tại B, và đọc độ võng tại A.
:::
