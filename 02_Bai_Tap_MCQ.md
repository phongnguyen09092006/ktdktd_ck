# Ngân Hàng Bài Tập Trắc Nghiệm (MCQ) — Kỹ Thuật Điều Khiển Tự Động (ME2009)

> Bộ tài liệu gồm **12 dạng bài tập** với **24 bài giải mẫu** và **120 bài tập tự luyện** (100% trắc nghiệm 4 phương án A, B, C, D — duy nhất 1 đáp án đúng, sắp xếp tăng dần theo độ khó **Dễ → Trung bình → Khó** trong từng dạng). Toàn bộ đáp án, lời giải chi tiết và nguồn trích dẫn cho bài tự luyện nằm ở nửa sau tài liệu.

## Mục lục 12 Dạng bài tập

1. **Dạng 1:** Rút gọn Sơ đồ khối & Chuyển đổi Đồ thị dòng tín hiệu (SFG) *(2 mẫu + 10 tự luyện)*
2. **Dạng 2:** Phân tích Đáp ứng thời gian Hệ bậc 1 & Hệ bậc 2 *(2 mẫu + 10 tự luyện)*
3. **Dạng 3:** Bộ điều khiển PID, PID gia số & Chỉnh định Ziegler–Nichols *(2 mẫu + 10 tự luyện)*
4. **Dạng 4:** Biểu đồ SFC, Phương trình Logic bước & Khóa liên động tuần tự *(2 mẫu + 10 tự luyện)*
5. **Dạng 5:** Biến đổi Laplace, Laplace ngược & Định lý Giá trị đầu / Giá trị cuối *(2 mẫu + 10 tự luyện)*
6. **Dạng 6:** Lập Hàm truyền từ PTVP / Mô hình hệ thống & Xác định Cực–Zero *(2 mẫu + 10 tự luyện)*
7. **Dạng 7:** Xét Ổn định & Tìm miền tham số K bằng Tiêu chuẩn Routh–Hurwitz *(2 mẫu + 10 tự luyện)*
8. **Dạng 8:** Thiết kế Bộ điều khiển bằng Phương pháp Gán cực (Pole Placement) *(2 mẫu + 10 tự luyện)*
9. **Dạng 9:** Dạng chuẩn Bode, Độ dốc tiệm cận, Biên độ/Pha & Độ dự trữ GM/PM *(2 mẫu + 10 tự luyện)*
10. **Dạng 10:** Cảm biến, Cầu Wheatstone, Hiệu chuẩn, Lọc RC, Lấy mẫu & ADC *(2 mẫu + 10 tự luyện)*
11. **Dạng 11:** Cơ cấu chấp hành, PWM, MOSFET & DAC *(2 mẫu + 10 tự luyện)*
12. **Dạng 12:** Điều khiển nhị phân có trễ Hysteresis & Ngưỡng Schmitt Trigger *(2 mẫu + 10 tự luyện)*

---

## Dạng 1: Rút gọn Sơ đồ khối & Chuyển đổi Đồ thị dòng tín hiệu (SFG)

### Phương pháp giải nhanh

- Bước 1: Xác định các cấu trúc cơ bản gồm khối nối tiếp (nhân hàm truyền), khối song song (cộng đại số) và vòng hồi tiếp âm $G/(1+GH)$ hoặc hồi tiếp dương $G/(1-GH)$.
- Bước 2: Khi các vòng lồng nhau hoặc giao nhau, dịch chuyển điểm cộng hoặc điểm rẽ nhánh theo quy tắc tương đương (bảo toàn hàm truyền tới mọi ngõ ra) để tách về dạng nối tiếp, song song và vòng kín.
- Bước 3: Khi đưa về hồi tiếp âm đơn vị thì đặt $1/H(s)$ trước điểm cộng và nhân $H(s)$ vào nhánh tiến; khi chuyển sang đồ thị dòng tín hiệu (SFG), nút biểu diễn tín hiệu với phép tổng ngầm luôn là cộng (+), nhánh biểu diễn khối hàm truyền.

### Bài giải mẫu

**Mẫu 1.1.** *(Khó)* Xét sơ đồ khối đa vòng sau: tín hiệu đặt $R(s)$ vào dấu $(+)$ của điểm cộng $S_1$, ngõ ra của $S_1$ đi qua khối $G_1(s)$ đến điểm rẽ nhánh $P_1$. Từ $P_1$ tách ra ba đường: (1) nhánh hồi tiếp dương $H_1(s)$ quay về dấu $(+)$ của $S_1$; (2) nhánh chính qua khối $G_2(s)$ đến điểm rẽ nhánh $P_2$; (3) nhánh tiến phụ qua khối $G_4(s)$ vào dấu $(+)$ của điểm cộng $S_2$. Từ $P_2$ tách ra hai đường: (1) nhánh hồi tiếp âm $H_2(s)$ quay về dấu $(-)$ của $S_1$; (2) nhánh qua khối $G_3(s)$ vào dấu $(+)$ của $S_2$. Ngõ ra của $S_2$ là $Y(s)$. Hàm truyền tương đương $\dfrac{Y(s)}{R(s)}$ là:

A. $\dfrac{G_1 G_2 G_3 + G_1 G_4}{1 - G_1 H_1 + G_1 G_2 H_2}$
B. $\dfrac{G_1 G_2 G_3 + G_1 G_4}{1 + G_1 H_1 - G_1 G_2 H_2}$
C. $\dfrac{G_1 G_2 G_3 + G_1 G_4}{1 + G_1 H_1 + G_1 G_2 H_2}$
D. $\dfrac{G_1 G_2 G_3 + G_4}{1 - G_1 H_1 + G_1 G_2 H_2}$

> **Lời giải mẫu:** Bước 1: Gọi $X_1(s)$ là ngõ ra của điểm cộng $S_1$. Khi đó ngõ ra tại $P_1$ là $G_1 X_1$ và tại $P_2$ là $G_1 G_2 X_1$.
> Bước 2: Tách hai nhánh tiến đi từ $P_1$ tới $S_2$ mắc song song: nhánh trên là $G_2 G_3$ và nhánh dưới là $G_4$, nên $Y = G_1(G_2 G_3 + G_4)X_1 = (G_1 G_2 G_3 + G_1 G_4)X_1$.
> Bước 3: Tại điểm cộng $S_1$, gom hồi tiếp dương qua $G_1 H_1$ và hồi tiếp âm qua $G_1 G_2 H_2$: $X_1 = R + G_1 H_1 X_1 - G_1 G_2 H_2 X_1 \Rightarrow X_1(1 - G_1 H_1 + G_1 G_2 H_2) = R$.
> Bước 4: Suy ra $\dfrac{Y(s)}{R(s)} = \dfrac{G_1 G_2 G_3 + G_1 G_4}{1 - G_1 H_1 + G_1 G_2 H_2}$.
>
> **Đáp án: A**

**Mẫu 1.2.** *(Trung bình)* Cho sơ đồ khối có khối tiền xử lý $H_1(s)$ đặt trước điểm cộng: tín hiệu vào $R(s)$ đi qua $H_1(s)$ cho $X_1(s)$ rồi vào nhánh $+$ của điểm cộng tạo $E(s) = X_1(s) - X_2(s)$. Nhánh tiến gồm bộ điều khiển $C(s)$ (tạo $U(s) = C(s)E(s)$) mắc nối tiếp với đối tượng $G(s)$ (tạo ngõ ra $Y(s) = G(s)U(s)$). Nhánh hồi tiếp đưa $Y(s)$ qua cảm biến $H_2(s)$ tạo $X_2(s)$ rồi quay về nhánh $-$ của điểm cộng. Khi chuyển sang đồ thị dòng tín hiệu (SFG) với các nút $R, X_1, E, U, Y, X_2$ và nhánh hồi tiếp $X_2 \to E$ mang trọng số $-1$, hàm truyền kín $Y(s)/R(s)$ bằng biểu thức nào sau đây?

A. $\dfrac{H_1 C G}{1 - C G H_2}$
B. $\dfrac{C G}{1 + C G H_2}$
C. $\dfrac{H_1 C G}{1 + C G H_2}$
D. $\dfrac{H_1 C G}{1 + C G H_2 + H_1 C G}$

> **Lời giải mẫu:** Từ cấu trúc đã cho, ta chuyển sang SFG với 6 nút $R, X_1, E, U, Y, X_2$ và các nhánh: $R \xrightarrow{H_1} X_1 \xrightarrow{1} E \xrightarrow{C} U \xrightarrow{G} Y$, cùng nhánh hồi tiếp $Y \xrightarrow{H_2} X_2 \xrightarrow{-1} E$. Viết hệ phương trình nút tại SFG (tổng ngầm tại mỗi nút là phép cộng): $X_1 = H_1 R$, $E = X_1 - X_2$, $U = CE$, $Y = GU$, $X_2 = H_2 Y$. Thế lần lượt vào phương trình ngõ ra: $Y = CG(H_1 R - H_2 Y) \Rightarrow Y(1 + CGH_2) = H_1 CG R \Rightarrow \dfrac{Y(s)}{R(s)} = \dfrac{H_1 CG}{1 + CGH_2}$ (tương đương nối tiếp khối $H_1$ với vòng hồi tiếp âm $\dfrac{CG}{1 + CGH_2}$). Kiểm chứng bằng đại số tại $s = 1$ với $R = 1$, $H_1 = 2$, $C = 1$, $G = \dfrac{1}{s+1} = 0.5$, $H_2 = 0.5$: giải hệ $E + 0.5Y = 2$ và $Y = 0.5E$ cho $Y = 0.8$, khớp $\dfrac{2 \cdot 1 \cdot 0.5}{1 + 1 \cdot 0.5 \cdot 0.5} = 0.8$.
>
> **Đáp án: C**

### Bài tập tự luyện

**Câu 1.** Một hệ thống có vòng kín bên trong gồm nhánh tiến $G_1(s) = \dfrac{6}{s+2}$ và hồi tiếp âm đơn vị $H_1(s) = 1$. Ngõ ra vòng trong mắc nối tiếp với khối $G_2(s) = \dfrac{2}{s+3}$. Toàn bộ nhánh tiến hợp thành được đóng vòng hồi tiếp âm bên ngoài với $H_2(s) = 0.5$. Hàm truyền kín $T(s) = \dfrac{Y(s)}{R(s)}$ là:

A. $\dfrac{12}{s^2 + 5s + 12}$
B. $\dfrac{12}{s^2 + 11s + 36}$
C. $\dfrac{12}{s^2 + 11s + 30}$
D. $\dfrac{12}{s^2 + 11s + 18}$

**Câu 2.** Một hệ thống gồm hai nhánh mắc song song đưa vào điểm cộng tạo tín hiệu $G_1(s) - G_2(s)$, trong đó $G_1(s) = \dfrac{2}{s+1}$ (dấu $+$) và $G_2(s) = \dfrac{1}{s+3}$ (dấu $-$). Ngõ ra của cụm song song này được mắc nối tiếp với khối $G_3(s) = \dfrac{s+3}{s+2}$. Hàm truyền rút gọn tương đương của toàn hệ là:

A. $\dfrac{s+5}{(s+1)(s+2)}$
B. $\dfrac{s+5}{s+2}$
C. $\dfrac{3s+7}{(s+1)(s+2)}$
D. $\dfrac{s+5}{(s+1)(s+3)}$

**Câu 3.** Tín hiệu $R(s)$ đi qua khối $G(s) = \dfrac{s+2}{s+5}$ rồi vào dấu $(+)$ của điểm cộng; nhánh còn lại $X(s)$ đi thẳng vào dấu $(-)$ của điểm cộng đó để tạo $Y(s) = G(s)R(s) - X(s)$. Nếu dời khối $G(s)$ xuôi chiều sang phía sau điểm cộng (giữ nguyên dấu $(-)$ của nhánh $X(s)$), cần chèn khối có hàm truyền nào vào nhánh $X(s)$ để $Y(s)$ không đổi?

A. $-\dfrac{s+2}{s+5}$
B. $\dfrac{s+5}{s+2}$
C. $-\dfrac{s+5}{s+2}$
D. $\dfrac{s+2}{s+5}$

**Câu 4.** Tín hiệu $U(s)$ đi qua khối $G(s) = \dfrac{4}{s+1}$ tạo ra $Y(s)$, ngay sau đó có điểm rẽ nhánh trích tín hiệu phụ $Z(s) = Y(s)$. Nếu dời khối $G(s)$ xuôi chiều sang phía sau điểm rẽ nhánh trên đường chính, cần chèn khối nào vào đường phụ để $Z(s)$ không đổi?

A. $\dfrac{4}{s+1}$
B. $\dfrac{16}{(s+1)^2}$
C. $1$
D. $\dfrac{s+1}{4}$

**Câu 5.** Một vòng hồi tiếp âm có hàm truyền nhánh tiến $G(s) = \dfrac{4}{s+3}$ và nhánh hồi tiếp $H(s) = \dfrac{s+1}{2}$. Để chuyển hệ về cấu trúc hồi tiếp âm đơn vị tương đương gồm khối tiền xử lý $F(s)$ đặt trước điểm cộng và nhánh tiến $G_{eq}(s)$ bên trong vòng hồi tiếp $H_{eq}(s) = 1$, cặp $\big(F(s),\; G_{eq}(s)\big)$ đúng là:

A. $F(s) = \dfrac{s+1}{2},\; G_{eq}(s) = \dfrac{8}{(s+1)(s+3)}$
B. $F(s) = \dfrac{2}{s+1},\; G_{eq}(s) = \dfrac{2(s+1)}{s+3}$
C. $F(s) = 1,\; G_{eq}(s) = \dfrac{2(s+1)}{s+3}$
D. $F(s) = \dfrac{2}{s+1},\; G_{eq}(s) = \dfrac{4}{s+3}$

**Câu 6.** Một sơ đồ khối hồi tiếp âm có phương trình nút $E(s) = R(s) - H(s)Y(s)$ và $Y(s) = G(s)E(s)$, với $G(s) = \dfrac{10}{s+5}$ và $H(s) = 0.2$. Khi biểu diễn bằng đồ thị dòng tín hiệu (SFG) qua các nút $R, E, Y$ (tổng ngầm tại nút luôn là cộng), trọng số nhánh $w_{YE}$ từ $Y$ về $E$ và hàm truyền $\dfrac{Y(s)}{R(s)}$ lần lượt là:

A. $w_{YE} = +0.2,\; \dfrac{Y(s)}{R(s)} = \dfrac{10}{s+7}$
B. $w_{YE} = -0.2,\; \dfrac{Y(s)}{R(s)} = \dfrac{10}{s+7}$
C. $w_{YE} = -0.2,\; \dfrac{Y(s)}{R(s)} = \dfrac{10}{s+3}$
D. $w_{YE} = +0.2,\; \dfrac{Y(s)}{R(s)} = \dfrac{10}{s+3}$

**Câu 7.** Trong một sơ đồ khối, điểm cộng có hai đầu vào là $U_1(s)$ (dấu $+$) và $X(s)$ (dấu $-$), cho ra $U_1(s) - X(s)$ rồi đi vào khối $G(s) = \dfrac{s+4}{s+2}$ để tạo ngõ ra $Y(s)$. Nếu dời khối $G(s)$ **ngược chiều (lùi)** sang trước điểm cộng và giữ nguyên dấu $-$ của nhánh phụ $X(s)$, ta phải chèn thêm khối truyền đạt nào trên nhánh $X(s)$ để giữ nguyên quan hệ vào–ra?

A. $-\dfrac{s+4}{s+2}$
B. $\dfrac{s+2}{s+4}$
C. $\dfrac{s+4}{s+2}$
D. $\dfrac{s+4}{(s+2)^2}$

**Câu 8.** Xét sơ đồ khối hai vòng lồng nhau: $R(s)$ đi vào dấu $(+)$ của $S_1$, qua $G_1(s) = \dfrac{2}{s+1}$, vào dấu $(+)$ của $S_2$, qua $G_2(s) = \dfrac{5}{s+4}$ tới điểm rẽ nhánh ra $Y(s)$. Từ $Y(s)$ có hai nhánh hồi tiếp: nhánh vòng trong $H_2(s) = 0.2$ quay về dấu $(+)$ của $S_2$ (hồi tiếp dương) và nhánh vòng ngoài $H_1(s) = 1$ quay về dấu $(-)$ của $S_1$ (hồi tiếp âm). Hàm truyền kín $\dfrac{Y(s)}{R(s)}$ là:

A. $\dfrac{10}{s^2 + 4s - 7}$
B. $\dfrac{10}{s^2 + 6s + 15}$
C. $\dfrac{10}{s^2 + 6s - 5}$
D. $\dfrac{10}{s^2 + 4s + 13}$

**Câu 9.** Xét một sơ đồ khối có điểm rẽ nhánh đặt ngay trước khối chính $G(s) = \dfrac{5}{s+4}$, trong đó nhánh rẽ phụ đi qua một khối sẵn có $G_4(s) = \dfrac{10}{s+4}$. Khi dời khối $G(s)$ trên nhánh chính **ngược chiều (lùi)** qua điểm rẽ nhánh (tức là đưa $G(s)$ về phía trước điểm rẽ nhánh) và rút gọn hai khối nối tiếp trên nhánh rẽ phụ, kết quả đúng là:

A. Chèn $\dfrac{s+4}{5}$, nhánh rẽ tương đương hằng số $2$
B. Chèn $\dfrac{s+4}{5}$, nhánh rẽ tương đương $\dfrac{2}{s+4}$
C. Chèn $\dfrac{5}{s+4}$, nhánh rẽ tương đương $\dfrac{50}{(s+4)^2}$
D. Chèn $\dfrac{s+4}{10}$, nhánh rẽ tương đương hằng số $1$

**Câu 10.** Cho hệ thống hai vòng hồi tiếp âm lồng nhau (có nhánh chung $G_1$) mô tả bởi các quan hệ tín hiệu: sai số đầu vào $E(s) = R(s) - H_1 V(s) - H_2 Y(s)$, tín hiệu trung gian $V(s) = G_1(s) E(s)$ và ngõ ra $Y(s) = G_2(s) V(s)$. Biết $G_1(s) = \dfrac{1}{s+1}$, $G_2(s) = \dfrac{4}{s+2}$, $H_1 = 1$ và $H_2 = 0.5$. Hàm truyền kín $Y(s)/R(s)$ sau khi rút gọn là:

A. $\dfrac{4}{s^2 + 4s + 8}$
B. $\dfrac{4}{s^2 + 4s + 4}$
C. $\dfrac{4}{s^2 + 4s + 6}$
D. $\dfrac{4}{s^2 + 2s + 2}$

---

## Dạng 2: Phân tích Đáp ứng thời gian Hệ bậc 1 & Hệ bậc 2

### Phương pháp giải nhanh

- Bước 1: Đưa phương trình vi phân hoặc hàm truyền về dạng chuẩn bậc 1 ($\tau\dot{y}+y=Ku$) hoặc bậc 2 ($\ddot{y}+2\zeta\omega_n\dot{y}+\omega_n^2 y=K\omega_n^2 u$) để trích xuất $K, \tau$ hoặc $\zeta, \omega_n$.
- Bước 2: Áp dụng đúng công thức chỉ tiêu: hệ bậc 1 dùng $y(t)=K\cdot u(1-e^{-t/\tau})$, $y(\tau)\approx 0.632y_{ss}$, $T_s\approx 4\tau$; hệ bậc 2 thiếu giảm chấn ($0<\zeta<1$) dùng $t_r, t_p, POT, t_s(2\%)$ hoặc $t_s(5\%)$.
- Bước 3: Với mô phỏng rời rạc bậc 1, cập nhật theo Euler thuận $y(k+1)=y(k)+\dfrac{\Delta t}{\tau}\big(Ku-y(k)\big)$; luôn kiểm tra đơn vị (s, rad/s) và nhớ nhân $100\%$ cho $POT$.

### Bài giải mẫu

**Mẫu 2.1.** *(Dễ)* Một hệ bậc 1 có phương trình $\tau\dot{y}(t) + y(t) = Ku(t)$ với $K = 2.5$, $\tau = 0.8\text{ s}$, điều kiện đầu $y(0) = 0$. Khi kích thích bằng tín hiệu nấc biên độ $u(t) = 2$ ($t \ge 0$), giá trị ngõ ra tại $t = \tau = 0.8\text{ s}$ và thời gian xác lập xấp xỉ $T_s \approx 4\tau$ lần lượt là:

A. $y(0.8) \approx 3.16,\; T_s \approx 2.4\text{ s}$
B. $y(0.8) \approx 3.16,\; T_s \approx 3.2\text{ s}$
C. $y(0.8) \approx 1.84,\; T_s \approx 3.2\text{ s}$
D. $y(0.8) \approx 1.58,\; T_s \approx 3.2\text{ s}$

> **Lời giải mẫu:** Bước 1: Giá trị xác lập với biên độ nấc $u = 2$ là $y_{ss} = K\cdot u = 2.5 \times 2 = 5.0$.
> Bước 2: Tại $t = \tau = 0.8\text{ s}$, đáp ứng bậc 1 đạt $y(\tau) = y_{ss}(1 - e^{-1}) \approx 5.0 \times 0.6321 \approx 3.16$.
> Bước 3: Thời gian xác lập xấp xỉ theo tiêu chuẩn $4\tau$ là $T_s \approx 4 \times 0.8 = 3.2\text{ s}$.
>
> **Đáp án: B**

**Mẫu 2.2.** *(Trung bình)* Một hệ bậc 2 chuẩn có $K = 1$, hệ số giảm chấn $\zeta = 0.4$ và tần số tự nhiên $\omega_n = 5\text{ rad/s}$. Khi chịu ngõ vào nấc đơn vị, bộ ba chỉ tiêu $(t_p,\; POT,\; t_s(2\%))$ gần đúng nhất là:

A. $t_p \approx 0.69\text{ s},\; POT \approx 25.4\%,\; t_s(2\%) \approx 1.50\text{ s}$
B. $t_p \approx 0.63\text{ s},\; POT \approx 25.4\%,\; t_s(2\%) \approx 2.00\text{ s}$
C. $t_p \approx 0.69\text{ s},\; POT \approx 0.25\%,\; t_s(2\%) \approx 2.00\text{ s}$
D. $t_p \approx 0.69\text{ s},\; POT \approx 25.4\%,\; t_s(2\%) \approx 2.00\text{ s}$

> **Lời giải mẫu:** Bước 1: Do $0 < \zeta = 0.4 < 1$, hệ thiếu giảm chấn. Thời gian đạt đỉnh: $t_p = \dfrac{\pi}{\omega_n\sqrt{1-\zeta^2}} = \dfrac{\pi}{5\sqrt{1-0.16}} = \dfrac{\pi}{4.5826} \approx 0.69\text{ s}$.
> Bước 2: Độ vọt lố: $POT = e^{-\frac{0.4\pi}{\sqrt{0.84}}}\times 100\% = e^{-1.3710}\times 100\% \approx 25.4\%$.
> Bước 3: Thời gian xác lập theo tiêu chuẩn $\pm 2\%$: $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n} = \dfrac{4}{0.4 \times 5} = 2.00\text{ s}$.
>
> **Đáp án: D**

### Bài tập tự luyện

**Câu 11.** Một cảm biến nhiệt bậc 1 có đáp ứng với bước nhảy nhiệt độ $40^\circ\text{C}$ (từ $0^\circ\text{C}$) đạt $25.28^\circ\text{C}$ tại $t = 12\text{ s}$. Hằng số thời gian $\tau$ và nhiệt độ tại $t = 24\text{ s}$ lần lượt xấp xỉ:

A. $\tau = 12\text{ s},\; y(24) \approx 34.59^\circ\text{C}$
B. $\tau = 6\text{ s},\; y(24) \approx 39.27^\circ\text{C}$
C. $\tau = 3\text{ s},\; y(24) \approx 39.99^\circ\text{C}$
D. $\tau = 12\text{ s},\; y(24) \approx 38.01^\circ\text{C}$

**Câu 12.** Một hệ quay cơ học tuân theo phương trình $J\dot{\omega} + b\omega = T_m$ với mô-men quán tính $J = 0.4\text{ kg}\cdot\text{m}^2$ và hệ số ma sát nhớt $b = 0.8\text{ N}\cdot\text{m}\cdot\text{s/rad}$. Khi đặt mô-men đầu vào $T_m = 4\text{ N}\cdot\text{m}$, hãy xác định hệ số khuếch đại tĩnh $K$, hằng số thời gian $\tau$ và tốc độ biến thiên tức thời $\dot{\omega}$ tại thời điểm $\omega = 2\text{ rad/s}$.

A. $K = 1.25\text{ rad/(N}\cdot\text{m}\cdot\text{s)}$; $\tau = 0.5\text{ s}$; $\dot{\omega} = 6.0\text{ rad/s}^2$
B. $K = 0.80\text{ rad/(N}\cdot\text{m}\cdot\text{s)}$; $\tau = 2.0\text{ s}$; $\dot{\omega} = 14.0\text{ rad/s}^2$
C. $K = 1.25\text{ rad/(N}\cdot\text{m}\cdot\text{s)}$; $\tau = 0.5\text{ s}$; $\dot{\omega} = 14.0\text{ rad/s}^2$
D. $K = 1.25\text{ rad/(N}\cdot\text{m}\cdot\text{s)}$; $\tau = 2.0\text{ s}$; $\dot{\omega} = 6.0\text{ rad/s}^2$

**Câu 13.** Một hệ bậc 2 chuẩn có phương trình vi phân $\ddot{y} + 6\dot{y} + 25y = 25u$ (điều kiện đầu bằng $0$). Dùng cặp công thức xấp xỉ bài giảng $t_r(10\text{–}90\%) \approx \dfrac{0.8 + 2.5\zeta}{\omega_n}$ và $t_r(0\text{–}100\%) \approx \dfrac{1.8}{\omega_n}$, hai giá trị thời gian tăng lần lượt là:

A. $0.46\text{ s}$ và $0.36\text{ s}$
B. $0.36\text{ s}$ và $0.46\text{ s}$
C. $0.58\text{ s}$ và $0.45\text{ s}$
D. $0.76\text{ s}$ và $0.36\text{ s}$

**Câu 14.** Cho hệ bậc 2 có phương trình $\ddot{y} + 4\dot{y} + 16y = 32u$ (điều kiện đầu bằng $0$) với ngõ vào nấc đơn vị $u(t) = 1$. Bộ ba giá trị $(POT,\; y_{peak},\; t_p)$ xấp xỉ là:

A. $POT \approx 16.3\%,\; y_{peak} \approx 2.33,\; t_p \approx 0.79\text{ s}$
B. $POT \approx 16.3\%,\; y_{peak} \approx 1.16,\; t_p \approx 0.91\text{ s}$
C. $POT \approx 16.3\%,\; y_{peak} \approx 2.33,\; t_p \approx 0.91\text{ s}$
D. $POT \approx 0.16\%,\; y_{peak} \approx 2.00,\; t_p \approx 0.91\text{ s}$

**Câu 15.** Một cơ cấu định vị bậc 2 có hàm truyền $G(s) = \dfrac{100}{s^2 + 8s + 100}$. Thời gian xác lập xấp xỉ theo tiêu chuẩn $\pm 2\%$ và $\pm 5\%$ lần lượt là:

A. $t_s(2\%) \approx 0.40\text{ s},\; t_s(5\%) \approx 0.30\text{ s}$
B. $t_s(2\%) \approx 0.50\text{ s},\; t_s(5\%) \approx 0.38\text{ s}$
C. $t_s(2\%) \approx 0.75\text{ s},\; t_s(5\%) \approx 1.00\text{ s}$
D. $t_s(2\%) \approx 1.00\text{ s},\; t_s(5\%) \approx 0.75\text{ s}$

**Câu 16.** Mô phỏng rời rạc hệ bậc 1 ($K = 2$, $\tau = 1.5\text{ s}$, ngõ vào nấc $u = 1$, $y(0) = 0$) bằng công thức Euler thuận $y(k+1) = y(k) + \dfrac{\Delta t}{\tau}\big(Ku - y(k)\big)$ với bước thời gian $\Delta t = 0.3\text{ s}$. Giá trị $y(2)$ (tại $t = 0.6\text{ s}$) là:

A. $0.66$
B. $0.80$
C. $0.36$
D. $0.72$

**Câu 17.** Một hệ lò xo–giảm chấn có phương trình chuyển động $m\ddot{x} + c\dot{x} + kx = F(t)$ với $m = 2\text{ kg}$, $k = 50\text{ N/m}$ và $c = 8\text{ N}\cdot\text{s/m}$. Hãy xác định tần số dao động riêng $\omega_n$, hệ số tắt dần $\zeta$, phân loại chế độ giảm chấn và hệ số cản tới hạn $c_{cr}$ để đạt $\zeta = 1$.

A. $\omega_n = 5\text{ rad/s}$, $\zeta = 0.4$, dưới tới hạn, $c_{cr} = 40\text{ N}\cdot\text{s/m}$
B. $\omega_n = 5\text{ rad/s}$, $\zeta = 0.4$, dưới tới hạn, $c_{cr} = 20\text{ N}\cdot\text{s/m}$
C. $\omega_n = 5\text{ rad/s}$, $\zeta = 0.8$, dưới tới hạn, $c_{cr} = 20\text{ N}\cdot\text{s/m}$
D. $\omega_n = 0.2\text{ rad/s}$, $\zeta = 0.4$, dưới tới hạn, $c_{cr} = 20\text{ N}\cdot\text{s/m}$

**Câu 18.** Một hệ bậc 2 thiếu giảm chấn cần thiết kế đạt độ vọt lố $POT = 16.30\%$ và thời gian xác lập $t_s(2\%) = 2.0\text{ s}$. Cặp thông số $(\zeta,\; \omega_n)$ gần đúng nhất là:

A. $\zeta = 0.7,\; \omega_n = 2.86\text{ rad/s}$
B. $\zeta = 0.5,\; \omega_n = 4.0\text{ rad/s}$
C. $\zeta = 0.5,\; \omega_n = 3.0\text{ rad/s}$
D. $\zeta = 0.5,\; \omega_n = 2.0\text{ rad/s}$

**Câu 19.** Thực nghiệm đáp ứng nấc đơn vị của một hệ bậc 2 dưới tới hạn thu được giá trị xác lập $y_{ss} = 2.0$, đỉnh đầu tiên $y_{\text{peak}} = 2.508$ xảy ra tại thời điểm $t_p = 0.686\text{ s}$. Dựa trên các công thức nhận dạng ngược và xấp xỉ $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n}$, $t_r(10\text{–}90\%) \approx \dfrac{0.8 + 2.5\zeta}{\omega_n}$, bộ thông số nào sau đây đúng nhất?

A. $\zeta \approx 0.40$; $\omega_n \approx 5.0\text{ rad/s}$; $t_s \approx 2.0\text{ s}$; $t_r \approx 0.36\text{ s}$
B. $\zeta \approx 0.40$; $\omega_n \approx 5.0\text{ rad/s}$; $t_s \approx 2.0\text{ s}$; $t_r \approx 1.80\text{ s}$
C. $\zeta \approx 0.254$; $\omega_n \approx 4.58\text{ rad/s}$; $t_s \approx 2.0\text{ s}$; $t_r \approx 0.36\text{ s}$
D. $\zeta \approx 0.40$; $\omega_n \approx 5.0\text{ rad/s}$; $t_s \approx 1.25\text{ s}$; $t_r \approx 0.36\text{ s}$

**Câu 20.** Một hệ bậc 2 có hệ số khuếch đại tĩnh $K = 1.5$, hệ số tắt dần $\zeta = 0.6$ và tần số riêng $\omega_n = 4\text{ rad/s}$ chịu tín hiệu đặt dạng nấc $u(t) = 2$ ($r = 2$). Tính sai số xác lập $e_{ss} = r_{ss} - y_{ss}$, khoảng dung sai $\pm 2\%$ quanh $y_{ss}$ và thời gian xác lập $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n}$.

A. $e_{ss} = -1.0$; khoảng $[2.94;\, 3.06]$; $t_s \approx 1.25\text{ s}$
B. $e_{ss} = -1.0$; khoảng $[2.94;\, 3.06]$; $t_s \approx 1.67\text{ s}$
C. $e_{ss} = +1.0$; khoảng $[2.94;\, 3.06]$; $t_s \approx 1.67\text{ s}$
D. $e_{ss} = -1.0$; khoảng $[1.96;\, 2.04]$; $t_s \approx 1.67\text{ s}$

---

## Dạng 3: Bộ điều khiển PID, PID gia số & Chỉnh định Ziegler–Nichols

### Phương pháp giải nhanh

- Bước 1: Phân loại đúng dạng bài: đánh giá sai số xác lập bộ P ($y_{ss}=\dfrac{K_p}{1+K_p}$ với hệ mẫu $\dot{y}=u-y, r=1$), chỉnh định Ziegler–Nichols vòng hở theo $(R, L)$ hay vòng kín theo $(K_u, P_u)$, hoặc tính PID số dạng gia số.
- Bước 2: Tra đúng công thức: Z-N vòng hở đặt tích $RL$ ở mẫu ($K_p=1/(RL), 0.9/(RL), 1.2/(RL)$); Z-N vòng kín dùng $K_u$ và $P_u$ (PI: $T_i=P_u/1.2$; PID: $T_i=P_u/2, T_d=P_u/8$).
- Bước 3: Với PID số dạng gia số, tính riêng ba số hạng $K_p(e(k)-e(k-1))$, $K_i T e(k)$ và $\dfrac{K_d}{T}(e(k)-2e(k-1)+e(k-2))$ rồi cộng vào $u(k-1)$, giữ chặt dấu âm/dương và đơn vị chu kỳ $T$.

### Bài giải mẫu

**Mẫu 3.1.** *(Trung bình)* Một bộ điều khiển PID số dạng gia số (vận tốc) chạy với chu kỳ lấy mẫu $T = 0.01\text{ s}$ và các hệ số $K_p = 2.5$, $K_i = 6$, $K_d = 0.05$. Biết $u(k-1) = 4.20$ và chuỗi sai lệch $e(k-2) = 1.0$, $e(k-1) = 0.6$, $e(k) = 0.3$. Giá trị tín hiệu điều khiển $u(k)$ là:

A. $5.468$
B. $3.473$
C. $5.750$
D. $3.968$

> **Lời giải mẫu:** Bước 1: Áp dụng $u(k) = u(k-1) + K_p\big(e(k)-e(k-1)\big) + K_i T e(k) + \dfrac{K_d}{T}\big(e(k)-2e(k-1)+e(k-2)\big)$.
> Bước 2: Tính từng số hạng:
> - $\Delta u_P = 2.5(0.3 - 0.6) = -0.750$.
> - $\Delta u_I = 6 \times 0.01 \times 0.3 = +0.018$.
> - $\Delta u_D = \dfrac{0.05}{0.01}(0.3 - 2\times 0.6 + 1.0) = 5 \times 0.1 = +0.500$.
> Bước 3: Cộng tổng: $u(k) = 4.20 - 0.750 + 0.018 + 0.500 = 3.968$.
>
> **Đáp án: D**

**Mẫu 3.2.** *(Trung bình)* Từ đường cong đáp ứng chữ S vòng hở khi đặt tín hiệu nấc đơn vị ($\Delta u = 1$), người ta đo được giá trị xác lập $y_{ss} = 4.0$. Tiếp tuyến tại điểm uốn cắt đường $y = 0$ tại $t = L = 1.5\text{ s}$ và cắt đường $y = 4.0$ tại $t = L + T = 9.5\text{ s}$. Theo phương pháp Ziegler–Nichols vòng hở cho bộ điều khiển **PID**, độ dốc $R = \Delta y/T$ và các thông số $(K_p, T_i, T_d)$ cùng cặp quy đổi $(K_i, K_d)$ là:

A. $R = 0.5\text{ s}^{-1}$; $K_p = 1.33$; $T_i = 3.0\text{ s}$; $T_d = 0.75\text{ s}$ ($K_i \approx 0.444$; $K_d = 1.00$)
B. $R = 0.5\text{ s}^{-1}$; $K_p = 1.60$; $T_i = 1.5\text{ s}$; $T_d = 0.75\text{ s}$ ($K_i \approx 1.067$; $K_d = 1.20$)
C. $R = 2.0\text{ s}^{-1}$; $K_p = 0.40$; $T_i = 3.0\text{ s}$; $T_d = 0.75\text{ s}$ ($K_i \approx 0.133$; $K_d = 0.30$)
D. $R = 0.5\text{ s}^{-1}$; $K_p = 1.60$; $T_i = 3.0\text{ s}$; $T_d = 0.75\text{ s}$ ($K_i \approx 0.533$; $K_d = 1.20$)

> **Lời giải mẫu:** Trước hết, tính khoảng thời gian tăng $T = (L + T) - L = 9.5 - 1.5 = 8.0\text{ s}$ và độ dốc tiếp tuyến $R = \dfrac{\Delta y}{T} = \dfrac{4.0}{8.0} = 0.5\text{ s}^{-1}$, suy ra $RL = 0.5 \times 1.5 = 0.75$. Theo bảng Ziegler–Nichols vòng hở cho bộ **PID**: $K_p = \dfrac{1.2}{RL} = \dfrac{1.2}{0.75} = 1.60$; $T_i = 2L = 3.0\text{ s}$; $T_d = 0.5L = 0.75\text{ s}$. Quy đổi sang dạng song song: $K_i = \dfrac{K_p}{T_i} = \dfrac{1.60}{3.0} = \dfrac{8}{15} \approx 0.533\text{ s}^{-1}$ và $K_d = K_p T_d = 1.60 \times 0.75 = 1.20\text{ s}$.
>
> **Đáp án: D**

### Bài tập tự luyện

**Câu 21.** Một đối tượng bậc 1 có phương trình $\dot{y}(t) = u(t) - y(t)$ được điều khiển bởi bộ tỷ lệ P ($u = K_p e$) với giá trị đặt nấc $r = 1$. Khi tăng $K_p$ từ $3$ lên $9$, sai số xác lập $e_{ss}$ giảm từ mức nào xuống mức nào?

A. Từ $0.75$ xuống $0.90$
B. Từ $0.25$ xuống $0.05$
C. Từ $0.25$ xuống $0.10$
D. Từ $0.33$ xuống $0.11$

**Câu 22.** Thí nghiệm vòng kín trên một hệ thống cho $K_u = 12$ và $P_u = 2.4\text{ s}$. Áp dụng Ziegler–Nichols vòng kín, giá trị $K_p$ của bộ P và cặp $(K_p,\; T_i)$ của bộ PI lần lượt là:

A. P: $K_p = 6.0$; PI: $K_p = 5.4,\; T_i = 2.0\text{ s}$
B. P: $K_p = 7.2$; PI: $K_p = 5.4,\; T_i = 2.0\text{ s}$
C. P: $K_p = 6.0$; PI: $K_p = 5.4,\; T_i = 0.3\text{ s}$
D. P: $K_p = 6.0$; PI: $K_p = 5.4,\; T_i = 1.2\text{ s}$

**Câu 23.** Từ đường cong đáp ứng nấc vòng hở của một lò nhiệt, đo được độ trễ $L = 2.0\text{ s}$ và độ dốc cực đại $R = 0.20\text{ }^\circ\text{C/s}$ (trên một đơn vị ngõ vào). Theo quy tắc Ziegler–Nichols vòng hở, bộ ba thông số $(K_p,\; T_i,\; T_d)$ của bộ điều khiển PID là:

A. $K_p = 0.12,\; T_i = 4.0\text{ s},\; T_d = 1.0\text{ s}$
B. $K_p = 3.0,\; T_i = 4.0\text{ s},\; T_d = 1.0\text{ s}$
C. $K_p = 3.0,\; T_i = 6.67\text{ s},\; T_d = 1.0\text{ s}$
D. $K_p = 2.25,\; T_i = 4.0\text{ s},\; T_d = 1.0\text{ s}$

**Câu 24.** Một hệ thống công nghiệp có thông số phản ứng vòng hở $R = 0.25\text{ s}^{-1}$ và $L = 1.2\text{ s}$. Theo bảng Ziegler–Nichols vòng hở, cặp thông số $(K_p,\; T_i)$ của bộ điều khiển PI là:

A. $K_p = 0.19,\; T_i = 4.0\text{ s}$
B. $K_p = 3.0,\; T_i = 4.0\text{ s}$
C. $K_p = 3.0,\; T_i = 2.4\text{ s}$
D. $K_p = 4.0,\; T_i = 2.4\text{ s}$

**Câu 25.** Khi chỉnh định vòng kín chỉ với bộ P, hệ thống bắt đầu dao động điều hòa duy trì tại độ lợi tới hạn $K_u = 10$ và chu kỳ dao động $P_u = 4.0\text{ s}$. Theo quy tắc Ziegler–Nichols vòng kín, bộ ba thông số $(K_p,\; T_i,\; T_d)$ của bộ điều khiển PID là:

A. $K_p = 4.5,\; T_i = 3.33\text{ s},\; T_d = 0.5\text{ s}$
B. $K_p = 5.0,\; T_i = 0.5\text{ s},\; T_d = 2.0\text{ s}$
C. $K_p = 6.0,\; T_i = 2.0\text{ s},\; T_d = 0.5\text{ s}$
D. $K_p = 6.0,\; T_i = 2.0\text{ s},\; T_d = 1.0\text{ s}$

**Câu 26.** Đối tượng bậc 1 có phương trình $\tau \dot{y} = u - y$ (với $\tau = 3\text{ s}$) được điều khiển bằng bộ tỷ lệ (P) theo luật $u = K_p(r - y)$ với giá trị đặt nấc đơn vị $r = 1$. Hãy xác định sai số xác lập $e_{ss}$ khi $K_p = 4$ và giá trị $K_{p,\min}$ nhỏ nhất (số nguyên) để sai số xác lập $e_{ss} \le 5\%$.

A. $e_{ss} = 20\%$ và $K_{p,\min} = 57$
B. $e_{ss} = 25\%$ và $K_{p,\min} = 19$
C. $e_{ss} = 20\%$ và $K_{p,\min} = 19$
D. $e_{ss} = 20\%$ và $K_{p,\min} = 20$

**Câu 27.** Từ đường cong đáp ứng nấc đơn vị vòng hở của một đối tượng công nghiệp, người ta xác định được độ trễ biểu kiến $L = 0.8\text{ s}$, hằng số thời gian biểu kiến $T = 4.0\text{ s}$ và độ thay đổi ngõ ra xác lập $\Delta y = 2.0$. Theo bảng Ziegler–Nichols vòng hở, giá trị độ dốc $R = \Delta y/T$ cùng hệ số khuếch đại $K_p$ cho bộ điều khiển **P** và bộ **PID** lần lượt là:

A. $R = 0.5\text{ s}^{-1}$; $K_{p,\text{P}} = 3.00$; $K_{p,\text{PID}} = 2.50$
B. $R = 2.0\text{ s}^{-1}$; $K_{p,\text{P}} = 0.625$; $K_{p,\text{PID}} = 0.75$
C. $R = 0.5\text{ s}^{-1}$; $K_{p,\text{P}} = 1.25$; $K_{p,\text{PID}} = 1.50$
D. $R = 0.5\text{ s}^{-1}$; $K_{p,\text{P}} = 2.50$; $K_{p,\text{PID}} = 3.00$

**Câu 28.** Một bộ điều khiển PID số dạng gia số có chu kỳ lấy mẫu $T = 0.02\text{ s}$, $K_p = 3.0$, $K_i = 25.0$, $K_d = 0.04$. Tại mẫu $k$, biết $u(k-1) = 10.00$, $e(k-2) = 0.8$, $e(k-1) = 0.2$, $e(k) = -0.1$. Giá trị điều khiển $u(k)$ là:

A. $9.06$
B. $9.65$
C. $10.05$
D. $7.20$

**Câu 29.** Một vòng điều khiển PID vị trí có khâu đạo hàm đặt trên tín hiệu đo (chống derivative kick) được rời rạc hóa theo Euler:
`e = r - y(k); integ = integ_prev + e*dt; u = Kp*e + Ki*integ - Kd*(y(k) - y_prev)/dt; y(k+1) = y(k) + dt*(u - y(k))/tau`.
Cho $r = 1$, $K_p = 4$, $K_i = 2$, $K_d = 0.2$, $\tau = 2\text{ s}$, $dt = 0.1\text{ s}$ và trạng thái ở bước hiện tại là `y_prev = 0.20`, `y(k) = 0.30`, `integ_prev = 0.50`. Giá trị `integ`, lệnh điều khiển `u(k)` và ngõ ra `y(k+1)` lần lượt là:

A. $\text{integ} = 0.57$; $u(k) = 3.74$; $y(k+1) = 0.472$
B. $\text{integ} = 0.57$; $u(k) = 4.14$; $y(k+1) = 0.492$
C. $\text{integ} = 1.20$; $u(k) = 5.00$; $y(k+1) = 0.535$
D. $\text{integ} = 0.57$; $u(k) = 3.94$; $y(k+1) = 0.482$

**Câu 30.** Một bộ điều khiển PID gia số rời rạc có chu kỳ lấy mẫu $T = 0.05\text{ s}$, thông số $K_p = 2$, $K_i = 10$, $K_d = 0.05$, tích hợp giới hạn tốc độ thay đổi ngõ ra (rate limiting) $|\Delta u| \le 0.50$ mỗi chu kỳ. Biết $u(k-1) = 3.00$ và ba mẫu sai số gần nhất là $e(k-2) = 0.2$, $e(k-1) = 0.4$, $e(k) = 0.8$. Giá trị $\Delta u$ chưa kẹp, ngõ ra $u(k)$ sau khi giới hạn và lý do dạng gia số thuận lợi cho kỹ thuật này là:

A. $\Delta u = 1.40$; $u(k) = 4.40$, vì chỉ kẹp sau khi đã cộng vào $u(k-1)$
B. $\Delta u = 9.00$; $u(k) = 3.50$, nhưng vẫn phải lưu tổng tích phân cũ
C. $\Delta u = 0.60$; $u(k) = 3.50$, nhờ tự xóa bộ tích phân sau mỗi chu kỳ
D. $\Delta u = 1.40$; $u(k) = 3.50$, nhờ kẹp gia số trước khi cộng $u(k-1)$

---

## Dạng 4: Biểu đồ SFC, Phương trình Logic bước & Khóa liên động tuần tự

### Phương pháp giải nhanh

- Xác định danh sách các bước tuần tự (bước khởi tạo `S0` vẽ khung chữ nhật đôi, các bước thường `S1, S2, ...` vẽ khung chữ nhật đơn) và các hành động gắn với từng bước.
- Liệt kê điều kiện chuyển tiếp `Transition i` giữa các bước liên tiếp dưới dạng tổ hợp logic `AND` / `OR` / `NOT` của cảm biến, nút nhấn hoặc bộ định thời.
- Áp dụng quy tắc logic bước đơn giản hóa: `Step 1 = Step 0 AND Transition 1`, `Step i = Step i-1 AND Transition i`, và gán ngõ ra theo `Action i = Step i`.
- Phân biệt rẽ nhánh / hội tụ chọn lựa (`OR`, một vạch ngang đơn) và song song (`AND`, hai vạch ngang đôi) để viết đúng điều kiện chuyển tiếp.
- Kiểm tra khóa liên động phần cứng (tiếp điểm thường đóng `NC` mắc nối tiếp chéo với cuộn dây đối nghịch) và đảm bảo các tín hiệu an toàn như `E_stop` được đưa vào logic dừng.

### Bài giải mẫu

**Mẫu 4.1.** *(Dễ)* Một chuỗi tuần tự SFC được mô hình hóa theo logic bước đơn giản hóa gồm `Step 0` (chờ) → (`T1 = Start AND Part`) → `Step 1` (`Action 1 = Clamp`) → (`T2 = Clamped`) → `Step 2` (`Action 2 = Drill`). Biết các phương trình điều khiển là `Step i = Step i-1 AND Transition i` và `Action i = Step i`. Khi `Step 0 = 1`, `Start = 1`, `Part = 1`, `Clamped = 0`, giá trị của bộ `(Step 1, Action 1, Step 2, Action 2)` và biểu thức đúng của `Step 2` là gì?

A. `(1, 1, 0, 0)` và `Step 2 = Step 1 AND Clamped`
B. `(1, 0, 0, 0)` và `Step 2 = Step 1 AND Clamped`
C. `(1, 1, 1, 1)` và `Step 2 = Step 1 OR Clamped`
D. `(0, 0, 0, 0)` và `Step 2 = Step 0 AND Clamped`

> **Lời giải mẫu:** Bước 1: Tính điều kiện chuyển tiếp `T1 = Start AND Part = 1 AND 1 = 1`.
> Bước 2: Áp dụng logic bước đơn giản hóa:
> - `Step 1 = Step 0 AND T1 = 1 AND 1 = 1`
> - `Action 1 = Step 1 = 1`
> Bước 3: Xét chuyển tiếp tiếp theo `T2 = Clamped = 0`:
> - `Step 2 = Step 1 AND Clamped = 1 AND 0 = 0`
> - `Action 2 = Step 2 = 0`
> Kết luận: Bộ trạng thái là `(1, 1, 0, 0)` và phương trình bước kế tiếp là `Step 2 = Step 1 AND Clamped`.
>
> **Đáp án: A**

**Mẫu 4.2.** *(Trung bình)* Một trạm phân loại sản phẩm trên băng tải gồm 4 bước tuần tự theo vòng lặp: `S0 (Idle)` $\to$ (`T1 = Part_sensor`) $\to$ `S1 (Convey)` $\to$ (`T2 = At_pusher`) $\to$ `S2 (Push)` $\to$ (`T3 = Limit_ext`) $\to$ `S3 (Retract)` $\to$ (`T4 = Limit_ret`) $\to$ `S0`. Áp dụng logic chuyển bước đơn giản hóa (`Step i = Step i-1 AND Ti`, `Action i = Step i`), xét ảnh chụp trạng thái tại một chu kỳ quét: `S0 = 0`, `S1 = 1`, `S2 = 0`, `At_pusher = 1`, `Limit_ext = 0`, `Limit_ret = 1`. Giá trị bộ 4 biến `(S2, Push, S3, Retract)` sau khi đánh giá phương trình bước là:

A. `(S2, Push, S3, Retract) = (1, 1, 1, 0)` do bỏ qua tín hiệu `Limit_ext = 0` khi xét bước kế tiếp.
B. `(S2, Push, S3, Retract) = (1, 1, 0, 0)` vì `S2` được kích hoạt còn `S3` vẫn bị chặn bởi `Limit_ext`.
C. `(S2, Push, S3, Retract) = (0, 0, 0, 0)` do giả sử bước `S1` không thể kích hoạt trực tiếp `S2`.
D. `(S2, Push, S3, Retract) = (1, 0, 0, 1)` vì đảo ngược vai trò đầu ra `Push` với công tắc `Limit_ret`.

> **Lời giải mẫu:** Theo quy tắc logic bước đơn giản hóa:
> - `S2 = S1 AND At_pusher = 1 AND 1 = 1` $\Rightarrow$ `Push = S2 = 1`.
> - `S3 = S2_prev AND Limit_ext = 0 AND 0 = 0` (kể cả khi dùng `S2 = 1` mới cập nhật thì `1 AND 0` vẫn bằng `0`) $\Rightarrow$ `Retract = S3 = 0`.
> - Như vậy `(S2, Push, S3, Retract) = (1, 1, 0, 0)`. Các bộ giá trị khác sai do bỏ qua điều kiện `Limit_ext = 0`, không kích hoạt `S2` khi `S1 AND At_pusher = 1`, hoặc gán nhầm tín hiệu `Limit_ret` cho hành động `Retract`.
>
> **Đáp án: B**

### Bài tập tự luyện

**Câu 31.** Một bộ điều khiển đèn giao thông chạy tuần tự theo vòng lặp `RED` → `GREEN` → `YELLOW` → `RED` với thời gian giữ từng bước lần lượt là $T_{\text{red}} = 20\text{ s}$, $T_{\text{green}} = 15\text{ s}$ và $T_{\text{yellow}} = 5\text{ s}$. Nếu tại $t = 0\text{ s}$ hệ bắt đầu bước `RED`, tổng chu kỳ $T_{\text{cycle}}$ và đèn đang sáng tại thời điểm $t = 112\text{ s}$ là gì?

A. $T_{\text{cycle}} = 35\text{ s}$; tại $t = 112\text{ s}$ đèn `RED` sáng
B. $T_{\text{cycle}} = 40\text{ s}$; tại $t = 112\text{ s}$ đèn `GREEN` sáng
C. $T_{\text{cycle}} = 40\text{ s}$; tại $t = 112\text{ s}$ đèn `RED` sáng
D. $T_{\text{cycle}} = 40\text{ s}$; tại $t = 112\text{ s}$ đèn `YELLOW` sáng

**Câu 32.** Xét biểu đồ SFC điều khiển bồn chứa: `S0` (khung đôi, nghỉ) chuyển sang `S1` (`Y_inlet = ON`) khi `Start AND Level = LOW`; `S1` chuyển sang `S2` (`Y_outlet = ON`) khi `Level = HIGH`; `S2` quay về `S0` khi `Level = LOW`. Giả sử hệ đang ở bước `S0`, bồn đang đầy (`Level = HIGH`), người vận hành nhấn `Start = 1`. Trạng thái kế tiếp và giá trị hai van `(Y_inlet, Y_outlet)` là gì?

A. Chuyển sang `S2`; `(Y_inlet, Y_outlet) = (0, 1)`
B. Giữ nguyên `S0`; `(Y_inlet, Y_outlet) = (0, 0)`
C. Chuyển sang `S1`; `(Y_inlet, Y_outlet) = (1, 0)`
D. Chuyển sang `S1`; `(Y_inlet, Y_outlet) = (1, 1)`

**Câu 33.** Một mạch điều khiển đèn dùng duy nhất một nút nhấn nhả (toggle pushbutton): mỗi lần phát hiện cạnh nhấn nút, trạng thái đèn đảo chiều theo chu trình `OFF` $\to$ `ON` $\to$ `OFF`. Giả sử ban đầu đèn ở trạng thái `OFF`. Trạng thái của đèn sau đúng 7 lần nhấn và nguyên nhân khiến logic tổ hợp (combinational logic) thuần túy không thể thực hiện bài toán này là:

A. Đèn `ON`; mạch tổ hợp không có bộ nhớ nên không thể nhớ trạng thái trước khi nhấn nút.
B. Đèn `ON`; mạch tổ hợp chỉ thiếu bộ định thời để duy trì độ rộng xung của mỗi lần nhấn nút.
C. Đèn `OFF`; số lần nhấn lẻ làm mạch tự động reset về trạng thái nghỉ ban đầu mỗi chu kỳ.
D. Đèn `OFF`; cùng một tín hiệu nút nhấn luôn cho duy nhất một ngõ ra cố định không đổi.

**Câu 34.** Trong biểu đồ SFC của một trạm đóng gói, từ bước `S1` hệ phải kích hoạt **đồng thời** hai nhánh `S2` (dán nhãn) và `S3` (đóng dấu) khi thỏa điều kiện `T1`, sau đó bước `S4` chỉ được phép kích hoạt khi **cả `S2` lẫn `S3` đều đã sẵn sàng** và thỏa `T2`. Ký hiệu vạch chuyển tiếp tại điểm rẽ nhánh/hội tụ và phương trình logic kích hoạt `S4` là gì?

A. Hai vạch ngang đôi; `S4 = (S2 OR S3) AND T2`
B. Hai vạch ngang đôi; `S4 = S2 AND S3 AND T2`
C. Một vạch ngang đơn; `S4 = (S2 OR S3) AND T2`
D. Một vạch ngang đơn; `S4 = S2 AND S3 AND T2`

**Câu 35.** Trong mạch rơ-le khóa liên động phần cứng giữa hai cuộn dây `K1` (quay thuận) và `K2` (quay nghịch): nhánh 1 mắc nối tiếp lệnh `FWD`, tiếp điểm thường đóng `NC K2` và cuộn `K1`; nhánh 2 mắc nối tiếp lệnh `REV`, tiếp điểm thường đóng `NC K1` và cuộn `K2`. Nếu `K1` đã được đóng điện trước (`FWD = 1, K1 = 1, K2 = 0`), sau đó nhấn thêm `REV = 1` trong khi vẫn giữ `FWD = 1`, trạng thái `(K1, K2)` và phương trình mạch là gì?

A. `(0, 0)` với $K_1 = \mathrm{FWD} \cdot \overline{K_2}$, $K_2 = \mathrm{REV} \cdot \overline{K_1}$
B. `(1, 1)` với $K_1 = \mathrm{FWD} \cdot K_2$, $K_2 = \mathrm{REV} \cdot K_1$
C. `(0, 1)` với $K_1 = \mathrm{FWD} \cdot \overline{K_2}$, $K_2 = \mathrm{REV} \cdot \overline{K_1}$
D. `(1, 0)` với $K_1 = \mathrm{FWD} \cdot \overline{K_2}$, $K_2 = \mathrm{REV} \cdot \overline{K_1}$

**Câu 36.** Một trạm phân loại trên băng tải dùng logic bước đơn giản hóa với điều kiện chuyển từ `Step 1` (cấp phôi) sang `Step 2` (đẩy phôi) là `T2 = (Metal OR Heavy) AND NOT(E_stop)` và ngõ ra `Action 2 = Step 2`. Tại thời điểm `Step 1 = 1`, `Metal = 0`, `Heavy = 1`, `E_stop = 1`, giá trị `(T2, Step 2, Action 2)` và vai trò an toàn đúng của nút dừng khẩn cấp `E_stop` là gì?

A. `(1, 1, 1)`; `E_stop` chỉ là tín hiệu điều khiển, vẫn cần cầu dao ngắt nguồn vật lý
B. `(1, 1, 0)`; `E_stop` chỉ là tín hiệu điều khiển, vẫn cần cầu dao ngắt nguồn vật lý
C. `(0, 0, 0)`; `E_stop` thay thế hoàn toàn cầu dao cách ly nguồn động lực chính
D. `(0, 0, 0)`; `E_stop` chỉ là tín hiệu điều khiển, vẫn cần cầu dao ngắt nguồn vật lý

**Câu 37.** Một biểu đồ SFC sử dụng cấu trúc rẽ nhánh chọn lựa `OR` từ bước `S1`: nhánh trái chuyển sang `S2` (đẩy phôi kim loại) khi `Metal = 1`, nhánh phải chuyển sang `S3` (đẩy phôi nhựa) khi `NOT(Metal) = 1`. Hai nhánh này hội tụ `OR` về bước chung `S4` khi có tín hiệu `Done_left` (từ `S2`) hoặc `Done_right` (từ `S3`). Ký hiệu vạch phân nhánh/hội tụ đúng trên biểu đồ SFC và phương trình logic kích hoạt bước `S4` là:

A. Một vạch ngang đơn; `S4 = (S2 AND Done_left) AND (S3 AND Done_right)`.
B. Hai vạch ngang đôi; `S4 = (S2 OR S3) AND (Done_left AND Done_right)`.
C. Một vạch ngang đơn; `S4 = (S2 AND Done_left) OR (S3 AND Done_right)`.
D. Hai vạch ngang đôi; `S4 = (S2 AND Done_left) OR (S3 AND Done_right)`.

**Câu 38.** Một bồn chứa nước dung tích $600\text{ L}$ bắt đầu từ mức $0$, được bơm đầy bởi bơm có lưu lượng không đổi $Q = 20\text{ L/phút}$. Bước điều khiển bơm chạy theo cơ chế chờ sự kiện (event-driven) cho tới khi cảm biến `Level_High = 1`. Kỹ sư thiết lập ngưỡng giám sát quá thời gian (timeout supervision) cao hơn $20\%$ so với thời gian bơm đầy lý thuyết. Ngưỡng `Timeout` cần đặt và hành động xử lý đúng khi quá thời gian mà `Level_High` vẫn bằng `0` là:

A. $36\text{ phút}$ ($2160\text{ s}$); bỏ qua tín hiệu cảm biến và ép chuyển tiếp sang bước xả kế tiếp.
B. $30\text{ phút}$ ($1800\text{ s}$); tự động dừng bơm nước và phát tín hiệu cảnh báo sự cố hệ thống.
C. $36\text{ phút}$ ($2160\text{ s}$); phát tín hiệu cảnh báo lỗi và dừng bơm nước để tránh tràn bồn.
D. $24\text{ phút}$ ($1440\text{ s}$); tự động dừng bơm nước và phát tín hiệu cảnh báo sự cố hệ thống.

**Câu 39.** Hai van điện từ `V_in` và `V_out` tuyệt đối không được mở đồng thời. Đoạn mã điều khiển phần mềm được viết thiếu nhánh `ELSE` như sau: `IF Open_in AND NOT V_out THEN V_in = 1; IF Open_out AND NOT V_in THEN V_out = 1;`. Ban đầu hệ thống đang ở `V_in = 1, V_out = 0`; sau đó tín hiệu lệnh đổi thành `Open_in = 0, Open_out = 1`. Trạng thái kẹt xảy ra và biện pháp sửa đúng chuẩn an toàn là:

A. Chuyển sang `V_in = 0, V_out = 1`; chỉ bị trễ một chu kỳ quét nên không cần sửa mã hay phần cứng.
B. Đóng cả `V_in = 0, V_out = 0`; vì hai câu lệnh `IF` liên tiếp tự động triệt tiêu trạng thái cũ.
C. Mở cả `V_in = 1, V_out = 1`; do điều kiện `NOT` mất hiệu lực khi đổi lệnh ở chu kỳ quét sau.
D. Kẹt `V_in = 1, V_out = 0`; cần bổ sung nhánh `ELSE` reset van và lắp thêm khóa chéo NC phần cứng.

**Câu 40.** Một ngã tư có chu trình đèn giao thông lặp lại mỗi chu kỳ gồm `RED` $25\text{ s}$, `GREEN` $20\text{ s}$, `YELLOW` $5\text{ s}$ (bắt đầu pha `RED` chu kỳ 1 tại $t = 0\text{ s}$). Nhánh song song `AND` cho người đi bộ (`Walk` $15\text{ s}$ $\to$ `Flash` $5\text{ s}$ $\to$ `Don't Walk`) chỉ kích hoạt đồng thời tại thời điểm bắt đầu pha `RED` khi có cờ yêu cầu `Ped_req = 1` đã được nhấn trong chu kỳ trước đó. Nếu người đi bộ nhấn nút gọi tại $t = 10\text{ s}$ (khi đèn xe đang `RED` của chu kỳ 1), thời điểm bắt đầu `Walk`, thời điểm kết thúc `Flash` và điều kiện hội tụ `AND` là:

A. Bắt đầu `Walk` tại $t = 50\text{ s}$, kết thúc `Flash` tại $t = 65\text{ s}$; chỉ cần nhánh đi bộ hoàn tất.
B. Bắt đầu `Walk` tại $t = 50\text{ s}$, kết thúc `Flash` tại $t = 70\text{ s}$; cả hai nhánh phải hoàn tất.
C. Bắt đầu `Walk` tại $t = 10\text{ s}$, kết thúc `Flash` tại $t = 30\text{ s}$; chỉ cần nhánh xe hoàn tất.
D. Bắt đầu `Walk` tại $t = 25\text{ s}$, kết thúc `Flash` tại $t = 45\text{ s}$; chỉ cần một nhánh hoàn tất.

---

## Dạng 5: Biến đổi Laplace, Laplace ngược & Định lý Giá trị đầu / Giá trị cuối

### Phương pháp giải nhanh

- Áp dụng bảng biến đổi Laplace cơ bản và tính chất tuyến tính $\mathcal{L}\{af(t)+bg(t)\}=aF(s)+bG(s)$ để biến đổi từng số hạng.
- Sử dụng các tính chất dịch thời gian $\mathcal{L}\{f(t-a)u(t-a)\}=e^{-as}F(s)$ và dịch tần số $\mathcal{L}\{e^{-at}f(t)\}=F(s+a)$ khi hàm có trễ hoặc nhân hàm mũ.
- Khi biến đổi phương trình vi phân có điều kiện đầu khác không, giữ đủ số hạng $\mathcal{L}\{f'\}=sF(s)-f(0)$ và $\mathcal{L}\{f''\}=s^2F(s)-sf(0)-f'(0)$.
- Để tìm Laplace ngược của hàm phân thức hữu tỉ có cực thực phân biệt, phân tích thành phân thức tối giản và tính hệ số thặng dư tại từng cực rồi tra bảng ngược.
- Trước khi áp dụng Định lý Giá trị cuối (FVT) $\lim_{s\to 0} sF(s)$, bắt buộc kiểm tra mọi cực của $sF(s)$ đều nằm hoàn toàn trong nửa mặt phẳng trái mở ($\operatorname{Re}(p) < 0$).

### Bài giải mẫu

**Mẫu 5.1.** *(Trung bình)* Cho ảnh Laplace $F(s) = \dfrac{4s^2 + 10s + 6}{s(s - 2)(s + 3)}$. Kết luận đúng về giá trị đầu $f(0^+)$ và khả năng áp dụng Định lý Giá trị cuối (FVT) để tìm $f(\infty)$ là gì?

A. $f(0^+) = 0$; không áp dụng được FVT vì $sF(s)$ có cực $s = 2$ ở nửa phải
B. $f(0^+) = -1$; $f(\infty) = 4$ khi lấy giới hạn ở $s \to 0$ và $s \to \infty$
C. $f(0^+) = 4$; $f(\infty) = -1$ theo giới hạn $s \to 0$ của $sF(s)$
D. $f(0^+) = 4$; không áp dụng được FVT vì $sF(s)$ có cực $s = 2$ ở nửa phải

> **Lời giải mẫu:** Xét tích $sF(s)$:
>
> $$
> sF(s) = \dfrac{4s^2 + 10s + 6}{(s - 2)(s + 3)} = \dfrac{4s^2 + 10s + 6}{s^2 + s - 6}
> $$
>
> 1. Giá trị đầu (IVT): vì $F(s)$ có bậc tử nhỏ hơn bậc mẫu nên:
>
> $$
> f(0^+) = \lim_{s\to\infty} sF(s) = \lim_{s\to\infty} \dfrac{4 + 10/s + 6/s^2}{1 + 1/s - 6/s^2} = 4
> $$
>
> 2. Kiểm tra điều kiện FVT: các cực của $sF(s)$ là $s = 2$ và $s = -3$. Do cực $s = 2 > 0$ nằm ở nửa mặt phẳng phải (RHP), $f(t)$ phân kỳ khi $t \to \infty$ nên không áp dụng được FVT (giá trị thế trực tiếp $\lim_{s\to 0} sF(s) = -1$ không phản ánh giá trị xác lập).
>
> **Đáp án: D**

**Mẫu 5.2.** *(Trung bình)* Tìm biến đổi Laplace ngược $y(t) = \mathcal{L}^{-1}\{Y(s)\}$ (với $t \ge 0$) của hàm:

$$
Y(s) = \dfrac{6}{s(s + 1)(s + 3)}
$$

A. $y(t) = 2 - 3e^{-t} + e^{-3t}$ ($t \ge 0$)
B. $y(t) = 2 - 3e^{t} + e^{3t}$ ($t \ge 0$)
C. $y(t) = 2 + 3e^{-t} + e^{-3t}$ ($t \ge 0$)
D. $y(t) = 6 - 3e^{-t} + e^{-3t}$ ($t \ge 0$)

> **Lời giải mẫu:** Vì mẫu số có ba cực thực phân biệt $s = 0, -1, -3$, ta khai triển phân thức tối giản:
>
> $$
> Y(s) = \dfrac{A}{s} + \dfrac{B}{s + 1} + \dfrac{C}{s + 3}
> $$
>
> Tính từng hệ số bằng phương pháp che nghiệm:
> - $A = \left.\dfrac{6}{(s+1)(s+3)}\right|_{s=0} = \dfrac{6}{1 \cdot 3} = 2$
> - $B = \left.\dfrac{6}{s(s+3)}\right|_{s=-1} = \dfrac{6}{(-1)(2)} = -3$
> - $C = \left.\dfrac{6}{s(s+1)}\right|_{s=-3} = \dfrac{6}{(-3)(-2)} = 1$
> Biến đổi ngược từng số hạng theo bảng Laplace cơ bản:
>
> $$
> y(t) = 2 - 3e^{-t} + e^{-3t} \quad (t \ge 0)
> $$
>
> Kiểm tra nhanh: $y(0) = 2 - 3 + 1 = 0$ và $y(\infty) = 2 = \lim_{s\to 0} sY(s)$.
>
> **Đáp án: A**

### Bài tập tự luyện

**Câu 41.** Áp dụng bảng biến đổi cơ bản và tính chất tuyến tính, biến đổi Laplace của hàm $f(t) = 3u(t) - 5e^{-2t} + 4\sin(3t)$ ($t \ge 0$) là:

A. $\dfrac{3}{s} - \dfrac{5}{s + 2} + \dfrac{4}{s^2 + 9}$
B. $\dfrac{3}{s} - \dfrac{5}{s + 2} + \dfrac{4s}{s^2 + 9}$
C. $\dfrac{3}{s} - \dfrac{5}{s + 2} + \dfrac{12}{s^2 + 9}$
D. $\dfrac{3}{s} - \dfrac{5}{s - 2} + \dfrac{12}{s^2 + 9}$

**Câu 42.** Cho ảnh Laplace của một tín hiệu đáp ứng là $F(s) = \dfrac{3s^2 + 8s + 12}{s(s+2)(s+3)}$. Sau khi kiểm tra điều kiện áp dụng các định lý giá trị đầu (IVT) và giá trị cuối (FVT), cặp giá trị đúng $(f(0^+), f(\infty))$ và kết luận về tính hợp lệ của FVT là:

A. $f(0^+) = 0$, $f(\infty) = 2$; FVT hợp lệ vì các cực của $sF(s)$ là $s = -2, -3$ đều có phần thực âm.
B. $f(0^+) = 2$, $f(\infty) = 3$; FVT hợp lệ vì tất cả các cực của $sF(s)$ nằm ở nửa trái mặt phẳng $s$.
C. $f(0^+) = 3$, không có $f(\infty)$; FVT mất hiệu lực do $F(s)$ có sẵn một cực nằm ngay tại $s = 0$.
D. $f(0^+) = 3$, $f(\infty) = 2$; FVT hợp lệ vì các cực của $sF(s)$ là $s = -2, -3$ đều ở bên trái.

**Câu 43.** Áp dụng tính chất dịch thời gian $\mathcal{L}\{f(t-a)u(t-a)\} = e^{-as}F(s)$, biến đổi Laplace của tín hiệu trễ $g(t) = 2(t - 3)e^{-4(t - 3)}u(t - 3)$ là:

A. $\dfrac{2e^{3s}}{(s + 4)^2}$
B. $\dfrac{2e^{-3s}}{s - 4}$
C. $\dfrac{2e^{-4s}}{(s + 3)^2}$
D. $\dfrac{2e^{-3s}}{(s + 4)^2}$

**Câu 44.** Áp dụng tính chất dịch tần số $\mathcal{L}\{e^{-at}f(t)\} = F(s + a)$, biến đổi Laplace của hàm $h(t) = e^{-2t}\cos(5t)$ ($t \ge 0$) là:

A. $\dfrac{s}{(s + 2)^2 + 25}$
B. $\dfrac{5}{(s + 2)^2 + 25}$
C. $\dfrac{s + 2}{(s + 2)^2 + 25}$
D. $\dfrac{s - 2}{(s - 2)^2 + 25}$

**Câu 45.** Cho phương trình vi phân $\ddot{y}(t) + 3\dot{y}(t) + 2y(t) = 4u(t)$ với ngõ vào nấc đơn vị $u(t)$ và điều kiện đầu $y(0) = 1$, $\dot{y}(0) = -2$. Biểu thức đúng của ảnh Laplace $Y(s)$ là:

A. $\dfrac{4}{s(s^2 + 3s + 2)}$
B. $\dfrac{s^2 - 2s + 4}{s(s^2 + 3s + 2)}$
C. $\dfrac{s^2 + 5s + 4}{s(s^2 + 3s + 2)}$
D. $\dfrac{s^2 + s + 4}{s(s^2 + 3s + 2)}$

**Câu 46.** Xét tín hiệu có ảnh Laplace $F(s) = \dfrac{6}{s(s^2 + 4)}$. Khẳng định nào sau đây đúng khi áp dụng Định lý Giá trị đầu (IVT) và Định lý Giá trị cuối (FVT)?

A. $f(0^+) = 0$; áp dụng được FVT và nhận được $f(\infty) = 1.5$
B. $f(0^+) = 0$; áp dụng được FVT và nhận được $f(\infty) = 0$
C. $f(0^+) = 0$; FVT không hợp lệ do cực $s = \pm j2$ trên trục ảo
D. $f(0^+) = 1.5$; không áp dụng được FVT vì $sF(s)$ có cực tại $s = 0$

**Câu 47.** Tìm biến đổi Laplace ngược $f(t)$ ($t \ge 0$) của hàm ảnh có cặp cực phức liên hợp $F(s) = \dfrac{2s + 10}{s^2 + 4s + 13}$.

A. $f(t) = e^{-2t}(2\cos 3t + \frac{10}{3}\sin 3t)$ với mọi $t \ge 0$.
B. $f(t) = e^{-2t}(2\cos 3t + 6\sin 3t)$ với mọi $t \ge 0$.
C. $f(t) = e^{-2t}(2\cos 3t + 2\sin 3t)$ với mọi $t \ge 0$.
D. $f(t) = e^{2t}(2\cos 3t + 2\sin 3t)$ với mọi $t \ge 0$.

**Câu 48.** Biến đổi Laplace ngược $f(t) = \mathcal{L}^{-1}\{F(s)\}$ ($t \ge 0$) của hàm phân thức $F(s) = \dfrac{5s + 14}{(s + 1)(s + 2)(s + 4)}$ là:

A. $f(t) = 3e^{t} - 2e^{2t} - e^{4t}$ ($t \ge 0$)
B. $f(t) = 3e^{-t} - 2e^{-2t} + e^{-4t}$ ($t \ge 0$)
C. $f(t) = 3e^{-t} + 2e^{-2t} - e^{-4t}$ ($t \ge 0$)
D. $f(t) = 3e^{-t} - 2e^{-2t} - e^{-4t}$ ($t \ge 0$)

**Câu 49.** Tìm biến đổi Laplace ngược $f(t)$ ($t \ge 0$) của hàm ảnh có cực thực bội cấp hai $F(s) = \dfrac{3s + 11}{(s+2)^2(s+3)}$ bằng phương pháp phân tích phân thức tối giản.

A. $f(t) = -2e^{-2t} + 5te^{-2t} + 2e^{-3t}$ với $t \ge 0$.
B. $f(t) = -2e^{-2t} + 5e^{-2t} + 2e^{-3t}$ với $t \ge 0$.
C. $f(t) = 2e^{-2t} + 5te^{-2t} - 2e^{-3t}$ với $t \ge 0$.
D. $f(t) = -5e^{-2t} + 2te^{-2t} + 5e^{-3t}$ với $t \ge 0$.

**Câu 50.** Giải phương trình vi phân bậc hai $\ddot{y} + 5\dot{y} + 6y = 0$ với điều kiện đầu khác không $y(0) = 2$ và $\dot{y}(0) = -1$ bằng biến đổi Laplace để tìm nghiệm tường minh $y(t)$ ($t \ge 0$).

A. $y(t) = 5e^{-2t} - 3e^{-3t}$ với $t \ge 0$ (thỏa mãn cả hai điều kiện đầu).
B. $y(t) = 5e^{-2t} + 3e^{-3t}$ với $t \ge 0$ (thỏa mãn cả hai điều kiện đầu).
C. $y(t) = 2e^{-2t} - e^{-3t}$ với $t \ge 0$ (thỏa mãn cả hai điều kiện đầu).
D. $y(t) = 3e^{-2t} - 5e^{-3t}$ với $t \ge 0$ (thỏa mãn cả hai điều kiện đầu).

---

## Dạng 6: Lập Hàm truyền từ PTVP / Mô hình hệ thống & Xác định Cực–Zero

### Phương pháp giải nhanh

- Biến đổi Laplace phương trình vi phân với mọi điều kiện đầu bằng $0$, sau đó lập tỉ số hàm truyền $G(s) = Y(s)/U(s) = N(s)/D(s)$.
- So sánh bậc tử $m$ và bậc mẫu $n$ để phân loại tính hợp thức: strictly proper ($m < n$), proper ($m \le n$), improper ($m > n$).
- Chuẩn hóa mẫu số về dạng bậc 1 $K/(\tau s + 1)$ hoặc bậc 2 $K\omega_n^2/(s^2 + 2\zeta\omega_n s + \omega_n^2)$ để đọc đúng độ lợi tĩnh $K = G(0)$, $\tau$, $\omega_n$, $\zeta$.
- Tìm các cực từ $D(s) = 0$ và các zero từ $N(s) = 0$; kiểm tra triệt tiêu cặp cực–zero chung (nếu có) và xác định cực trội gần trục ảo $j\omega$ nhất.
- Tính hằng số thời gian $\tau = 1/|\operatorname{Re}(p_d)|$ và thời gian xác lập xấp xỉ $t_s(2\%) \approx 4\tau$, $t_s(5\%) \approx 3\tau$; với sơ đồ nhiều khối dùng $G_1G_2$ (nối tiếp) và $G/(1+GH)$ (hồi tiếp âm).

### Bài giải mẫu

**Mẫu 6.1.** *(Trung bình)* Một hệ tuyến tính bậc nhất được mô tả bởi phương trình vi phân $4\dot{y}(t) + 2y(t) = 6u(t)$ với điều kiện đầu bằng $0$. Hàm truyền $G(s) = Y(s)/U(s)$, độ lợi tĩnh (DC gain) $K$ và hằng số thời gian $\tau$ lần lượt là:

A. $G(s) = \dfrac{3}{2s + 1}$, $K = 3$, $\tau = 2\text{ s}$
B. $G(s) = \dfrac{3}{2s + 1}$, $K = 3$, $\tau = 0.5\text{ s}$
C. $G(s) = \dfrac{3}{2s + 1}$, $K = \dfrac{1}{3}$, $\tau = 4\text{ s}$
D. $G(s) = \dfrac{6}{4s + 2}$, $K = 6$, $\tau = 4\text{ s}$

> **Lời giải mẫu:** Bước 1: Lấy biến đổi Laplace hai vế với điều kiện đầu bằng $0$:
>
> $$
> (4s + 2)Y(s) = 6U(s) \implies G(s) = \dfrac{Y(s)}{U(s)} = \dfrac{6}{4s + 2}
> $$
>
> Bước 2: Chia cả tử và mẫu cho hệ số tự do của mẫu ($a_0 = 2$) để đưa về dạng chuẩn bậc 1 $G(s) = \dfrac{K}{\tau s + 1}$:
>
> $$
> G(s) = \dfrac{3}{2s + 1}
> $$
>
> Bước 3: Đọc trực tiếp $K = 3$ (cũng chính là $G(0) = 6/2 = 3$) và $\tau = 2\text{ s}$. Kiểm chứng qua cực hệ thống: $p = -0.5 \implies \tau = 1/|-0.5| = 2\text{ s}$.
>
> **Đáp án: A**

**Mẫu 6.2.** *(Trung bình)* Cho hàm truyền của một hệ tuyến tính bất biến: $G(s) = \dfrac{20(s + 5)}{s^2 + 6s + 25}$. Các thông số gồm điểm không (zero), cặp cực phức $-\sigma \pm j\omega_d$, tần số tự nhiên $\omega_n$, hệ số giảm chấn $\zeta$, hằng số thời gian $\tau = 1/\sigma$, thời gian xác lập xấp xỉ $t_s(2\%) \approx 4\tau$ và độ lợi tĩnh $G(0)$ lần lượt là:

A. $z=-5$; $p=-3\pm j4$; $\omega_n=5$; $\zeta=0.6$; $\tau\approx 0.33\text{ s}$; $t_s\approx 1.33\text{ s}$; $G(0)=20$.
B. $z=-5$; $p=-3\pm j4$; $\omega_n=5$; $\zeta=0.6$; $\tau\approx 0.33\text{ s}$; $t_s\approx 1.33\text{ s}$; $G(0)=4$.
C. $z=-5$; $p=-3\pm j4$; $\omega_n=5$; $\zeta=1.2$; $\tau\approx 0.33\text{ s}$; $t_s\approx 1.00\text{ s}$; $G(0)=4$.
D. $z=+5$; $p=-3\pm j4$; $\omega_n=5$; $\zeta=0.6$; $\tau=0.20\text{ s}$; $t_s\approx 0.80\text{ s}$; $G(0)=4$.

> **Lời giải mẫu:**
> - **Zero:** $s + 5 = 0 \Rightarrow z = -5$.
> - **Cực:** $s^2 + 6s + 25 = (s+3)^2 + 4^2 = 0 \Rightarrow p = -3 \pm j4$ ($\sigma = 3\text{ s}^{-1}$, $\omega_d = 4\text{ rad/s}$).
> - **Thông số bậc 2:** $\omega_n = \sqrt{25} = 5\text{ rad/s}$; $2\zeta\omega_n = 6 \Rightarrow \zeta = \dfrac{6}{2 \cdot 5} = 0.6$.
> - **Hằng số thời gian & xác lập:** $\tau = \dfrac{1}{\sigma} = \dfrac{1}{3} \approx 0.33\text{ s}$; $t_s(2\%) \approx 4\tau = \dfrac{4}{3} \approx 1.33\text{ s}$.
> - **Độ lợi tĩnh:** $G(0) = \dfrac{20 \cdot 5}{25} = 4$.
>
> **Đáp án: B**

### Bài tập tự luyện

**Câu 51.** Cho ba hàm truyền:

$$
G_1(s) = \dfrac{2s + 1}{s^2 + 3s + 2}, \quad G_2(s) = \dfrac{4s^2 + 5}{2s^2 + s + 1}, \quad G_3(s) = \dfrac{s^3 + 1}{s^2 + 4s + 3}
$$

Phân loại đúng theo quan hệ bậc tử $m$ và bậc mẫu $n$ của $(G_1, G_2, G_3)$ lần lượt là:

A. (`strictly proper`, `proper`, `strictly proper`)
B. (`strictly proper`, `improper`, `proper`)
C. (`proper`, `strictly proper`, `improper`)
D. (`strictly proper`, `proper`, `improper`)

**Câu 52.** Cho hàm truyền $G(s) = \dfrac{3(s - 2)}{s^2 + 7s + 10}$. Tập hợp các cực (poles) và zero (zeros) của hệ thống là:

A. Cực: $s = -2, -5$; Zero: $s = -2$
B. Cực: $s = 2$; Zero: $s = -2, -5$
C. Cực: $s = 2, 5$; Zero: $s = -2$
D. Cực: $s = -2, -5$; Zero: $s = 2$

**Câu 53.** Một hệ bậc hai có phương trình vi phân $2\ddot{y}(t) + 12\dot{y}(t) + 50y(t) = 100u(t)$ với điều kiện đầu bằng $0$. Tần số tự nhiên $\omega_n$, hệ số giảm chấn $\zeta$ và độ lợi tĩnh $K$ của hệ là:

A. $\omega_n = 5\text{ rad/s}$, $\zeta = 1.2$, $K = 2$
B. $\omega_n = 5\text{ rad/s}$, $\zeta = 0.6$, $K = 2$
C. $\omega_n = 25\text{ rad/s}$, $\zeta = 0.12$, $K = 2$
D. $\omega_n = 5\text{ rad/s}$, $\zeta = 0.6$, $K = 0.5$

**Câu 54.** Một hệ thống ổn định có hàm truyền $G(s) = \dfrac{40}{(s + 0.5)(s + 4)(s + 20)}$. Cực trội (dominant pole) và thời gian xác lập xấp xỉ theo tiêu chuẩn $2\%$ ($t_s \approx 4\tau$) và $5\%$ ($t_s \approx 3\tau$) của hệ là:

A. $p_d = -4$; $t_s(2\%) \approx 1.0\text{ s}$, $t_s(5\%) \approx 0.75\text{ s}$
B. $p_d = -20$; $t_s(2\%) \approx 0.2\text{ s}$, $t_s(5\%) \approx 0.15\text{ s}$
C. $p_d = -0.5$; $t_s(2\%) \approx 8.0\text{ s}$, $t_s(5\%) \approx 6.0\text{ s}$
D. $p_d = -0.5$; $t_s(2\%) \approx 2.0\text{ s}$, $t_s(5\%) \approx 1.5\text{ s}$

**Câu 55.** Cho hàm truyền $G(s) = \dfrac{6(s + 3)}{(s + 1)(s + 3)(s + 6)}$. Sau khi thực hiện triệt tiêu cực–zero chung nằm ở nửa trái mặt phẳng phức, hàm truyền rút gọn $G_r(s)$, bậc hiệu dụng và độ lợi tĩnh $G_r(0)$ là:

A. $G_r(s) = \dfrac{6}{(s + 1)(s + 3)}$, bậc $2$, $G_r(0) = 2$
B. $G_r(s) = \dfrac{6}{(s + 1)(s + 6)}$, bậc $2$, $G_r(0) = 6$
C. $G_r(s) = \dfrac{6}{(s + 1)(s + 6)}$, bậc $2$, $G_r(0) = 1$
D. $G_r(s) = \dfrac{6}{(s + 1)(s + 3)(s + 6)}$, bậc $3$, $G_r(0) = \dfrac{1}{3}$

**Câu 56.** Một hệ tuyến tính được mô tả bởi phương trình vi phân $\ddot{y} + 7\dot{y} + 12y = 3\dot{u} + 15u$ với mọi điều kiện đầu bằng $0$. Hàm truyền $G(s) = Y(s)/U(s)$, các cực, điểm không và độ lợi tĩnh $G(0)$ của hệ là:

A. $G(s)=\dfrac{s^2+7s+12}{3s+15}$; cực $s=-5$; zero $s=-3, -4$; $G(0)=0.80$.
B. $G(s)=\dfrac{3s+15}{s^2+7s+12}$; cực $s=-3, -4$; zero $s=-5$; $G(0)=3.00$.
C. $G(s)=\dfrac{3s+15}{s^2+7s+12}$; cực $s=-3, -4$; zero $s=-5$; $G(0)=1.25$.
D. $G(s)=\dfrac{15s+3}{s^2+7s+12}$; cực $s=-3, -4$; zero $s=-0.2$; $G(0)=0.25$.

**Câu 57.** Hai khối $G_1(s) = \dfrac{4}{s+1}$ và $G_2(s) = \dfrac{2}{s+3}$ được mắc song song để tạo thành nhánh thuận $G(s)$, sau đó đóng vòng hồi tiếp âm đơn vị ($H(s) = 1$). Hàm truyền vòng kín $T(s)$, tần số tự nhiên $\omega_n$, hệ số giảm chấn $\zeta$ và phân loại chế độ giảm chấn là:

A. $T(s)=\dfrac{8}{s^2+4s+11}$; $\omega_n \approx 3.32$; $\zeta \approx 0.60$; thiếu giảm chấn.
B. $T(s)=\dfrac{6s+14}{s^2-2s-11}$; $\omega_n$ không thực; hệ vòng kín không ổn định.
C. $T(s)=\dfrac{6s+14}{s^2+10s+17}$; $\omega_n \approx 4.12$; $\zeta \approx 1.21$; giảm chấn tới hạn.
D. $T(s)=\dfrac{6s+14}{s^2+10s+17}$; $\omega_n \approx 4.12$; $\zeta \approx 1.21$; quá giảm chấn.

**Câu 58.** Một hệ hồi tiếp âm đơn vị ($H(s) = 1$) gồm bộ điều khiển $C(s) = 2 + \dfrac{3}{s}$ mắc nối tiếp với đối tượng $G(s) = \dfrac{2}{s + 1}$. Hàm truyền vòng kín $T(s) = \dfrac{Y(s)}{R(s)}$ và các cực vòng kín của hệ là:

A. $T(s) = \dfrac{4s + 6}{s^2 + 5s + 6}$; cực: $s = 2, 3$
B. $T(s) = \dfrac{4s + 6}{s^2 - 3s - 6}$; cực không phải số nguyên âm
C. $T(s) = \dfrac{4s + 6}{s^2 + 3s}$; cực: $s = 0, -3$
D. $T(s) = \dfrac{4s + 6}{s^2 + 5s + 6}$; cực: $s = -2, -3$

**Câu 59.** Một hệ thống điều khiển tuyến tính bậc hai có đúng một điểm không tại $s = -4$, một cặp cực phức liên hợp tại $s = -2 \pm j4$ và độ lợi tĩnh $G(0) = 5$. Hàm truyền $G(s)$, hằng số thời gian $\tau$ và tần số dao động tắt dần $\omega_d$ của hệ là:

A. $G(s)=\dfrac{25(s+4)}{s^2+4s+20}$; $\tau=0.25\text{ s}$; $\omega_d=2\text{ rad/s}$.
B. $G(s)=\dfrac{25(s-4)}{s^2+4s+20}$; $\tau=0.5\text{ s}$; $\omega_d=4\text{ rad/s}$.
C. $G(s)=\dfrac{25(s+4)}{s^2+4s+20}$; $\tau=0.5\text{ s}$; $\omega_d=4\text{ rad/s}$.
D. $G(s)=\dfrac{5(s+4)}{s^2+4s+20}$; $\tau=0.5\text{ s}$; $\omega_d=4\text{ rad/s}$.

**Câu 60.** Một hệ bậc một có cực duy nhất tại $s = -0.25$ (tức $\tau = 4\text{ s}$). Dùng công thức chính xác $t_s = -\tau \ln(\Delta)$, giá trị thời gian xác lập theo tiêu chuẩn dung sai $\Delta = 1\%$ ($0.01$) và $\Delta = 10\%$ ($0.10$) cùng mức chênh lệch so với quy tắc xấp xỉ $4\tau = 16\text{ s}$ là:

A. $t_s(1\%) \approx 8.00\text{ s}$ ($-8.00\text{ s}$); $t_s(10\%) \approx 4.00\text{ s}$ ($-12.00\text{ s}$).
B. $t_s(1\%) \approx 18.42\text{ s}$ ($+2.42\text{ s}$); $t_s(10\%) \approx 9.21\text{ s}$ ($-6.79\text{ s}$).
C. $t_s(1\%) \approx 15.65\text{ s}$ ($-0.35\text{ s}$); $t_s(10\%) \approx 9.21\text{ s}$ ($-6.79\text{ s}$).
D. $t_s(1\%) \approx 18.42\text{ s}$ ($+2.42\text{ s}$); $t_s(10\%) \approx 12.00\text{ s}$ ($-4.00\text{ s}$).

---

## Dạng 7: Xét Ổn định & Tìm miền tham số K bằng Tiêu chuẩn Routh–Hurwitz

### Phương pháp giải nhanh

- Bước 1 — Kiểm tra điều kiện cần: Xét đa thức đặc trưng $D(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_0 = 0$. Hệ chỉ có thể ổn định khi mọi hệ số $a_0, \dots, a_n$ đều hiện diện và cùng dấu (chuẩn hóa $a_n > 0$). Nếu thiếu hệ số hoặc trái dấu, kết luận ngay hệ không ổn định.
- Bước 2 — Lập bảng Routh: Hàng $s^n$ gồm $a_n, a_{n-2}, a_{n-4}, \dots$; hàng $s^{n-1}$ gồm $a_{n-1}, a_{n-3}, a_{n-5}, \dots$. Tính các hàng tiếp theo bằng quy tắc chéo $b_1 = \frac{a_{n-1}a_{n-2} - a_n a_{n-3}}{a_{n-1}}$, $c_1 = \frac{b_1 a_{n-3} - a_{n-1} b_2}{b_1}$.
- Bước 3 — Xử lý trường hợp đặc biệt 1 (phần tử cột 1 bằng $0$, các phần tử còn lại trong hàng khác $0$): Thay số $0$ bằng $\varepsilon > 0$, tiếp tục lập bảng và xét giới hạn dấu của cột 1 khi $\varepsilon \to 0^+$.
- Bước 4 — Xử lý trường hợp đặc biệt 2 (cả hàng bằng $0$): Lập đa thức phụ $A(s)$ từ hàng ngay phía trên hàng toàn $0$; thay hàng toàn $0$ bằng các hệ số của đạo hàm $\frac{dA(s)}{ds}$. Giải $A(s) = 0$ để tìm cặp cực đối xứng (trục $j\omega$ hoặc thực đối dấu) và tần số dao động tới hạn $\omega$.
- Bước 5 — Kết luận ổn định và tìm miền tham số: Số lần đổi dấu ở cột 1 bằng số cực nằm ở nửa mặt phẳng phải (RHP). Hệ ổn định khi và chỉ khi mọi phần tử cột 1 cùng dấu dương; với bài toán tìm $K$ hoặc $(a, b)$, giải đồng thời tất cả bất đẳng thức cột 1 $> 0$ (kể cả $a_0 > 0$).

### Bài giải mẫu

**Mẫu 7.1.** *(Trung bình)* Cho phương trình đặc trưng của một hệ hồi tiếp âm đơn vị: $s^4 + 2s^3 + 4s^2 + 8s + 10 = 0$. Áp dụng tiêu chuẩn Routh–Hurwitz, kết luận nào đúng về tính ổn định và phân bố cực của hệ?

A. Hệ không ổn định, có 1 cực ở nửa mặt phẳng phải (RHP) và 3 cực ở nửa mặt phẳng trái (LHP).
B. Hệ không ổn định, có 2 cực ở nửa mặt phẳng phải (RHP) và 2 cực ở nửa mặt phẳng trái (LHP).
C. Hệ ổn định, có 4 cực ở nửa mặt phẳng trái (LHP) và 0 cực ở nửa mặt phẳng phải (RHP).
D. Hệ ổn định biên, có 2 cực đơn trên trục ảo $j\omega$ và 2 cực ở nửa mặt phẳng trái (LHP).

> **Lời giải mẫu:** 1. Điều kiện cần: Mọi hệ số $1, 2, 4, 8, 10$ đều hiện diện và dương nên thỏa điều kiện cần.
> 2. Lập bảng Routh:
> - Hàng $s^4$: $1,\; 4,\; 10$
> - Hàng $s^3$: $2,\; 8,\; 0$
> - Hàng $s^2$: $b_1 = \frac{2\cdot 4 - 1\cdot 8}{2} = 0$, $b_2 = \frac{2\cdot 10 - 1\cdot 0}{2} = 10$. Đây là trường hợp đặc biệt 1 (cột 1 bằng $0$, hàng khác $0$). Thay $0$ bằng $\varepsilon > 0$, hàng $s^2$ trở thành $\varepsilon,\; 10$.
> - Hàng $s^1$: $c_1 = \frac{\varepsilon\cdot 8 - 2\cdot 10}{\varepsilon} = 8 - \frac{20}{\varepsilon}$. Khi $\varepsilon \to 0^+$, $c_1 \to -\infty < 0$.
> - Hàng $s^0$: $d_1 = 10 > 0$.
> 3. Đếm số lần đổi dấu ở cột 1 khi $\varepsilon \to 0^+$: $(+1) \to (+2) \to (+\varepsilon) \to (-\infty) \to (+10)$. Dãy dấu là $+, +, +, -, +$, có đúng 2 lần đổi dấu.
> 4. Kết luận: Hệ không ổn định, có 2 cực RHP, 0 cực trên trục ảo và 2 cực LHP.
>
> **Đáp án: B**

**Mẫu 7.2.** *(Khó)* Một hệ hồi tiếp âm đơn vị gồm đối tượng $G(s) = \frac{1}{s(s-1)(s+5)}$ và bộ điều khiển PD $C(s) = as + b$ ($a, b \in \mathbb{R}$). Miền tham số $(a, b)$ để hệ kín ổn định là:

A. $b \ge 0$ và $a - \frac{b}{5} > 4$
B. $b > 0$ và $a - \frac{b}{4} > 5$
C. $b > 0$ và $a + \frac{b}{4} > 5$
D. $a > 5$ và $b > 0$ với mọi $a, b$ độc lập

> **Lời giải mẫu:** 1. Phương trình đặc trưng vòng kín:
> $1 + C(s)G(s) = 0 \iff s(s-1)(s+5) + (as + b) = 0$.
> Khai triển: $s(s^2 + 4s - 5) + as + b = 0 \iff s^3 + 4s^2 + (a - 5)s + b = 0$.
> 2. Lập bảng Routh:
> - Hàng $s^3$: $1,\; a - 5$
> - Hàng $s^2$: $4,\; b$
> - Hàng $s^1$: $b_1 = \frac{4(a - 5) - 1\cdot b}{4} = a - 5 - \frac{b}{4}$
> - Hàng $s^0$: $c_1 = b$
> 3. Điều kiện ổn định (mọi phần tử cột 1 dương):
> - $a_3 = 1 > 0$, $a_2 = 4 > 0$ (đã thỏa)
> - $c_1 = b > 0$
> - $b_1 = a - 5 - \frac{b}{4} > 0 \iff a - \frac{b}{4} > 5$ (tương đương $4a - b > 20$).
> Lưu ý: riêng $a > 5$ và $b > 0$ chưa đủ vì $b$ lớn có thể làm $a - b/4 \le 5$.
>
> **Đáp án: B**

### Bài tập tự luyện

**Câu 61.** Trong các phương trình đặc trưng sau, phương trình nào kết luận được **chắc chắn không ổn định** ngay từ điều kiện cần của tiêu chuẩn Routh–Hurwitz?

A. $s^3 + 4s^2 + 5s + 2 = 0$
B. $s^3 + 6s^2 + 11s + 6 = 0$
C. $s^3 + 4s + 8 = 0$
D. $s^3 + 3s^2 + 3s + 1 = 0$

**Câu 62.** Cho phương trình đặc trưng $s^3 + 2s^2 + 3s + 10 = 0$. Theo tiêu chuẩn Routh–Hurwitz, số cực nằm ở nửa mặt phẳng phải (RHP) của hệ là:

A. 3 cực RHP (hệ không ổn định).
B. 2 cực RHP (hệ không ổn định).
C. 1 cực RHP (hệ không ổn định).
D. 0 cực RHP (hệ ổn định).

**Câu 63.** Cho bốn hệ thống tuyến tính bất biến có tập cực lần lượt là: (I) $\{-1,\; -2 \pm j3\}$; (II) $\{0,\; -2,\; -5\}$; (III) $\{0,\; 0,\; -3\}$; (IV) $\{\pm j4,\; -1\}$. Phân loại đúng trạng thái ổn định của từng hệ là:

A. (I) Ổn định; (II) Không ổn định; (III) Không ổn định; (IV) Ổn định biên.
B. (I) Ổn định; (II) Ổn định biên; (III) Không ổn định; (IV) Ổn định biên.
C. (I) Ổn định; (II) Ổn định biên; (III) Ổn định biên; (IV) Không ổn định.
D. (I) Ổn định biên; (II) Ổn định biên; (III) Không ổn định; (IV) Ổn định.

**Câu 64.** Cho hệ thống có phương trình đặc trưng $s^4 + s^3 + 2s^2 + 5s + 3 = 0$. Dãy phần tử cột 1 của bảng Routh và số cực RHP lần lượt là:

A. Cột 1: $[1,\; 1,\; -3,\; 4,\; 3]$; có 1 cực RHP.
B. Cột 1: $[1,\; 1,\; -3,\; 6,\; 3]$; có 2 cực RHP.
C. Cột 1: $[1,\; 1,\; 3,\; 4,\; 3]$; có 0 cực RHP.
D. Cột 1: $[1,\; 1,\; -3,\; -6,\; 3]$; có 2 cực RHP.

**Câu 65.** Cho phương trình đặc trưng $s^4 + 2s^3 + 11s^2 + 18s + 18 = 0$. Áp dụng tiêu chuẩn Routh–Hurwitz (đa thức phụ $A(s)$), kết luận nào đúng?

A. Hệ ổn định biên với cặp cực $s = \pm j3$ và tần số dao động $\omega = 3\text{ rad/s}$.
B. Hệ ổn định biên với cặp cực $s = \pm j9$ và tần số dao động $\omega = 9\text{ rad/s}$.
C. Hệ không ổn định với 2 cực RHP và 2 cực nằm trên trục ảo $j\omega$.
D. Hệ ổn định tiệm cận vì toàn bộ 4 cực đều nằm bên trái trục ảo.

**Câu 66.** Hệ hồi tiếp âm đơn vị có hàm truyền vòng hở $G(s) = \frac{K}{s(s+3)(s+5)}$ ($K \in \mathbb{R}$). Miền giá trị của $K$ để hệ kín ổn định và tần số dao động tới hạn $\omega_u$ tại biên ổn định là:

A. $0 < K < 120$ và $\omega_u = \sqrt{15}\text{ rad/s}$
B. $0 < K < 15$ và $\omega_u = \sqrt{8}\text{ rad/s}$
C. $0 < K < 120$ và $\omega_u = 15\text{ rad/s}$
D. $K < 120$ và $\omega_u = \sqrt{15}\text{ rad/s}$

**Câu 67.** Để ổn định hóa đối tượng bậc 1 không ổn định $G(s) = \dfrac{1}{s - 3}$ trong vòng hồi tiếp âm đơn vị, người ta dùng bộ điều khiển PI $C(s) = K_p + \dfrac{K_i}{s}$. Miền giá trị $(K_p, K_i)$ để hệ kín ổn định tiệm cận là:

A. $K_p > 3$ và $K_i > 0$.
B. $K_p < 3$ và $K_i > 0$.
C. $K_p > -3$ và $K_i > 0$.
D. $K_p > 0$ và $K_i > 3$.

**Câu 68.** Cho hệ thống bậc 4 có phương trình đặc trưng $s^4 + 4s^3 + 6s^2 + 8s + K = 0$. Tìm miền giá trị của $K$ để hệ kín ổn định tiệm cận.

A. $0 < K < 6$
B. $0 < K < 8$
C. $0 < K < 16$
D. $K < 8$

**Câu 69.** Xét đối tượng không ổn định $G(s) = \dfrac{1}{(s - 1)(s + 2)(s + 3)}$ mắc trong vòng hồi tiếp âm đơn vị với bộ điều khiển PD $C(s) = K_d s + K_p$. Điều kiện cần và đủ theo tiêu chuẩn Routh–Hurwitz để hệ kín ổn định tiệm cận là:

A. $K_p < 6$ và $4K_d + K_p > 10$.
B. $K_p > 6$ và $K_d - K_p > -10$.
C. $K_p > 6$ và $4K_d - K_p > -10$.
D. $K_p > -6$ và $4K_d - K_p > 10$.

**Câu 70.** Xét phương trình đặc trưng $s^5 + s^4 + 2s^3 + 2s^2 + 9s + 9 = 0$ (mọi hệ số đều dương). Khi lập bảng Routh–Hurwitz, hàng $s^3$ xuất hiện toàn số $0$. Kết luận nào sau đây là chính xác về tính ổn định và số cực nằm ở nửa mặt phẳng phải (RHP)?

A. Không ổn định, có đúng hai cực RHP từ đa thức phụ $A(s) = s^4 + 2s^2 + 9$.
B. Ổn định biên, không có cực RHP và có hai cặp cực đơn nằm trên trục $j\omega$.
C. Không ổn định, có đúng một cực RHP và bốn cực còn lại ở nửa trái (LHP).
D. Ổn định tiệm cận, vì tất cả hệ số của phương trình đặc trưng đều dương.

---

## Dạng 8: Thiết kế Bộ điều khiển bằng Phương pháp Gán cực (Pole Placement)

### Phương pháp giải nhanh

- Bước 1 — Chuyển chỉ tiêu thời gian sang miền cực mong muốn: Dùng $POT = e^{-\frac{\zeta\pi}{\sqrt{1-\zeta^2}}}\times 100\%$ để tìm $\zeta_{\min}$ (ràng buộc $|\theta| \le \arccos\zeta_{\min}$), $t_r \approx \frac{1.8}{\omega_n}$ để tìm $\omega_{n,\min}$, và $t_s(2\%) \approx \frac{4}{\zeta\omega_n}$ (hoặc $t_s(5\%) \approx \frac{3}{\zeta\omega_n}$) để tìm $\sigma_{\min}$ ($\operatorname{Re}(s) \le -\sigma_{\min}$).
- Bước 2 — Chọn cấu trúc bộ điều khiển và lập phương trình đặc trưng vòng kín: Với hồi tiếp âm đơn vị và $G_p(s) = N(s)/D(s)$, PD cho $D(s) + (K_d s + K_p)N(s) = 0$ (zero $-K_p/K_d$); PI cho $sD(s) + (K_p s + K_i)N(s) = 0$ (zero $-K_i/K_p$); PID cho $sD(s) + (K_d s^2 + K_p s + K_i)N(s) = 0$.
- Bước 3 — Xác định đa thức đặc trưng mong muốn $D^*(s)$: Nếu bậc vòng kín cao hơn 2, đặt cặp cực trội $p_{1,2} = -\sigma \pm j\omega_d$ trong miền khả thi và đặt cực không trội thỏa quy tắc $|\operatorname{Re}(p_{\text{không trội}})| \ge (4\text{–}5)\times |\operatorname{Re}(p_{\text{trội}})|$.
- Bước 4 — So khớp hệ số: Đồng nhất $D_{cl}(s) \equiv D^*(s) = (s - p_1)(s - p_2)\cdots(s - p_k)$ để giải ra các hệ số $(K_p, K_i, K_d)$.
- Bước 5 — Kiểm tra sai số xác lập và ảnh hưởng của zero: Với đầu vào nấc đơn vị, hệ Loại 0 dùng P/PD có $e_{ss} = \frac{1}{1 + K_p G_p(0)} \neq 0$ (cần PI/PID để $e_{ss} = 0$), còn hệ Loại 1 đạt $e_{ss} = 0$ ngay với P/PD. Zero của bộ điều khiển có thể làm tăng $POT$ thực tế so với mô hình bậc 2 chuẩn.

### Bài giải mẫu

**Mẫu 8.1.** *(Khó)* Cho đối tượng $G_p(s) = \frac{10}{(s+1)(s+4)}$ điều khiển hồi tiếp âm đơn vị bằng bộ PID $G_c(s) = K_p + \frac{K_i}{s} + K_d s$. Chọn cặp cực trội mong muốn $p_{1,2} = -2 \pm j2$ và cực thứ ba đặt theo quy tắc $5\times |\operatorname{Re}(p_{\text{trội}})|$. Bộ thông số $(K_p, K_i, K_d)$ đúng là:

A. $K_p = 2.4,\; K_i = 4.0,\; K_d = 0.5$
B. $K_p = 4.4,\; K_i = 4.8,\; K_d = 0.9$
C. $K_p = 4.4,\; K_i = 8.0,\; K_d = 0.9$
D. $K_p = 4.8,\; K_i = 8.0,\; K_d = 1.4$

> **Lời giải mẫu:** 1. Xác định cực không trội: $|\operatorname{Re}(p_{\text{trội}})| = 2$, áp dụng quy tắc $5\times$ ta chọn $p_3 = -5 \times 2 = -10$.
> 2. Đa thức đặc trưng mong muốn:
> $D^*(s) = \big((s+2)^2 + 2^2\big)(s + 10) = (s^2 + 4s + 8)(s + 10) = s^3 + 14s^2 + 48s + 80$.
> 3. Đa thức đặc trưng thực tế với bộ PID $G_c(s) = \frac{K_d s^2 + K_p s + K_i}{s}$:
> $D_{cl}(s) = s(s+1)(s+4) + 10(K_d s^2 + K_p s + K_i)$
> $= s^3 + (5 + 10K_d)s^2 + (4 + 10K_p)s + 10K_i$.
> 4. So khớp hệ số $D_{cl}(s) \equiv D^*(s)$:
> - Bậc $s^2$: $5 + 10K_d = 14 \implies K_d = 0.9$
> - Bậc $s^1$: $4 + 10K_p = 48 \implies K_p = 4.4$
> - Bậc $s^0$: $10K_i = 80 \implies K_i = 8.0$
> 5. Nhờ khâu tích phân $1/s$, hệ kín đạt $e_{ss} = 0$ với đầu vào nấc đơn vị.
>
> **Đáp án: C**

**Mẫu 8.2.** *(Trung bình)* Cho đối tượng $G_p(s) = \dfrac{2}{s(s + 2)}$ điều khiển hồi tiếp âm đơn vị bởi bộ PD $G_c(s) = K_p + K_d s$. Yêu cầu chất lượng gồm $POT \le 5\%$ ($\zeta \ge 0.69$), $t_r \le 0.45\text{ s}$ ($\omega_n \ge 4\text{ rad/s}$) và $t_s(2\%) \le 1.0\text{ s}$ ($\sigma \ge 4$). Nếu chọn cặp cực mong muốn có biên dự trữ $p_{1,2} = -5 \pm j5$, cặp thông số $(K_p, K_d)$ cần thiết là:

A. $K_p = 4$ và $K_d = 25$.
B. $K_p = 25$ và $K_d = 4$.
C. $K_p = 50$ và $K_d = 8$.
D. $K_p = 25$ và $K_d = 5$.

> **Lời giải mẫu:** Bước 1: Kiểm tra cặp cực $p_{1,2} = -5 \pm j5$: ta có $\sigma = 5 > 4$, $\omega_n = \sqrt{5^2 + 5^2} = 5\sqrt{2} \approx 7.07 > 4\text{ rad/s}$ và $\zeta = 5/\omega_n = 1/\sqrt{2} \approx 0.707 > 0.69$, đều thỏa cả ba yêu cầu ($POT \approx 4.32\%$, $t_r \approx 0.255\text{ s}$, $t_s(2\%) = 0.80\text{ s}$). Bước 2: Đa thức đặc trưng mong muốn là $D^*(s) = (s + 5)^2 + 5^2 = s^2 + 10s + 50$. Bước 3: Phương trình đặc trưng vòng kín là $1 + G_c(s)G_p(s) = 0 \Leftrightarrow s(s + 2) + 2(K_p + K_d s) = 0 \Leftrightarrow s^2 + (2 + 2K_d)s + 2K_p = 0$. Bước 4: Đồng nhất hệ số: $2 + 2K_d = 10 \Rightarrow K_d = 4$ và $2K_p = 50 \Rightarrow K_p = 25$.
>
> **Đáp án: B**

### Bài tập tự luyện

**Câu 71.** Một hệ bậc 2 chuẩn cần thỏa đồng thời các chỉ tiêu: $POT \le 10\%$, $t_r \le 0.5\text{ s}$ (dùng $t_r \approx 1.8/\omega_n$) và $t_s(2\%) \le 1.0\text{ s}$. Miền khả thi của $(\zeta, \omega_n, \sigma)$ trên mặt phẳng $s$ là:

A. $\zeta \ge 0.90,\; \omega_n \ge 3.6\text{ rad/s},\; \sigma \ge 4.0\text{ rad/s}$
B. $\zeta \ge 0.59,\; \omega_n \ge 1.8\text{ rad/s},\; \sigma \ge 4.0\text{ rad/s}$
C. $\zeta \ge 0.59,\; \omega_n \ge 3.6\text{ rad/s},\; \sigma \ge 3.0\text{ rad/s}$
D. $\zeta \ge 0.59,\; \omega_n \ge 3.6\text{ rad/s},\; \sigma \ge 4.0\text{ rad/s}$

**Câu 72.** Cho đối tượng $G_p(s) = \frac{5}{s(s+3)}$ hồi tiếp âm đơn vị với bộ điều khiển PD $G_c(s) = K_p + K_d s$. Để gán hai cực vòng kín tại $p_{1,2} = -4 \pm j3$, bộ hệ số $(K_p, K_d)$ và vị trí zero $z$ của bộ điều khiển là:

A. $K_p = 5.0,\; K_d = 1.0,\; z = -0.2$
B. $K_p = 5.0,\; K_d = 1.0,\; z = +5.0$
C. $K_p = 5.0,\; K_d = 1.0,\; z = -5.0$
D. $K_p = 25.0,\; K_d = 5.0,\; z = -5.0$

**Câu 73.** Xét hai hệ hồi tiếp âm đơn vị cùng dùng bộ điều khiển PD $G_c(s) = 4 + 0.5s$: Hệ A có $G_{pA}(s) = \frac{6}{(s+2)(s+3)}$ (Loại 0) và Hệ B có $G_{pB}(s) = \frac{6}{s(s+3)}$ (Loại 1). Sai số xác lập $e_{ss}$ với đầu vào nấc đơn vị của hai hệ lần lượt là:

A. $e_{ss,A} = 0.25$ và $e_{ss,B} = 0$
B. $e_{ss,A} = 0.2$ và $e_{ss,B} = 0$
C. $e_{ss,A} = 0.2$ và $e_{ss,B} = 0.2$
D. $e_{ss,A} = 0$ và $e_{ss,B} = 0$

**Câu 74.** Cho đối tượng bậc 1 $G_p(s) = \frac{4}{s+2}$ hồi tiếp âm đơn vị với bộ điều khiển PI $G_c(s) = K_p + \frac{K_i}{s}$. Để đặt cặp cực vòng kín tại $p_{1,2} = -3 \pm j4$, giá trị $(K_p, K_i)$ và zero của bộ PI là:

A. $K_p = 1.5,\; K_i = 6.25,\; z = -4.17$
B. $K_p = 4.0,\; K_i = 25.0,\; z = -6.25$
C. $K_p = 1.0,\; K_i = 6.25,\; z = -0.16$
D. $K_p = 1.0,\; K_i = 6.25,\; z = -6.25$

**Câu 75.** Một hệ kín bậc 3 có cặp cực trội mong muốn $p_{1,2} = -3 \pm j4$. Chọn cực thực không trội $p_3$ theo ngưỡng $5\times |\operatorname{Re}(p_{\text{trội}})|$, vị trí $p_3$ và đa thức đặc trưng mong muốn $D^*(s)$ tương ứng là:

A. $p_3 = -25$; $D^*(s) = s^3 + 31s^2 + 175s + 625$
B. $p_3 = -20$; $D^*(s) = s^3 + 26s^2 + 145s + 500$
C. $p_3 = -15$; $D^*(s) = s^3 + 21s^2 + 105s + 375$
D. $p_3 = -15$; $D^*(s) = s^3 + 21s^2 + 115s + 375$

**Câu 76.** Cho đối tượng Loại 1 $G_p(s) = \frac{1}{s(s+4)}$ hồi tiếp âm đơn vị với bộ điều khiển tỷ lệ P $G_c(s) = K_p$. Giá trị $K_p$ để hệ kín đạt hệ số giảm chấn $\zeta = 0.5$ cùng thời gian xác lập $t_s(2\%)$ và độ vọt lố $POT$ tương ứng là:

A. $K_p = 16,\; t_s(2\%) = 2.0\text{ s},\; POT \approx 16.3\%$
B. $K_p = 4,\; t_s(2\%) = 2.0\text{ s},\; POT \approx 16.3\%$
C. $K_p = 16,\; t_s(2\%) = 2.0\text{ s},\; POT \approx 50.0\%$
D. $K_p = 16,\; t_s(2\%) = 1.0\text{ s},\; POT \approx 16.3\%$

**Câu 77.** Một hệ kín bậc 2 yêu cầu đồng thời $POT \le 16.3\%$ ($\zeta \ge 0.50$), $t_r \le 0.36\text{ s}$ ($\omega_n \ge 5.0\text{ rad/s}$) và $t_s(2\%) \le 1.0\text{ s}$ ($\sigma \ge 4.0$). Cặp cực nào sau đây là cặp duy nhất nằm trong miền thiết kế khả thi trên mặt phẳng $s$?

A. $p_{1,2} = -4.2 \pm j1.5$.
B. $p_{1,2} = -4.0 \pm j7.5$.
C. $p_{1,2} = -4.5 \pm j3.0$.
D. $p_{1,2} = -3.5 \pm j4.0$.

**Câu 78.** Cho đối tượng Loại 0 $G_p(s) = \dfrac{4}{(s + 1)(s + 2)}$ điều khiển hồi tiếp âm đơn vị bằng bộ P/PD. Giá trị $K_{p,\min}$ để sai số xác lập với tín hiệu nấc đơn vị thỏa $e_{ss} \le 0.05$ và thời gian xác lập tiêu chuẩn $5\%$ ($t_s(5\%)$) ứng với cặp cực trội $p_{1,2} = -3 \pm j3$ lần lượt là:

A. $K_{p,\min} = 19.0$ và $t_s(5\%) = 1.00\text{ s}$.
B. $K_{p,\min} = 10.0$ và $t_s(5\%) = 1.00\text{ s}$.
C. $K_{p,\min} = 9.5$ và $t_s(5\%) = 1.33\text{ s}$.
D. $K_{p,\min} = 9.5$ và $t_s(5\%) = 1.00\text{ s}$.

**Câu 79.** Cho đối tượng Loại 0 có hàm truyền $G_p(s) = \dfrac{5}{(s + 1)(s + 3)}$ mắc hồi tiếp âm đơn vị với bộ PID $G_c(s) = K_p + \dfrac{K_i}{s} + K_d s$. Chọn cặp cực trội $p_{1,2} = -3 \pm j4$ và đặt cực phụ thứ ba theo quy tắc $p_3 = -4\lvert\operatorname{Re}(p_{\text{trội}})\rvert$. Bộ thông số $(K_p, K_i, K_d)$ tương ứng là:

A. $K_p = 14.0,\; K_i = 60.0,\; K_d = 3.2$.
B. $K_p = 19.4,\; K_i = 60.0,\; K_d = 3.6$.
C. $K_p = 18.8,\; K_i = 60.0,\; K_d = 2.8$.
D. $K_p = 18.8,\; K_i = 50.0,\; K_d = 2.8$.

**Câu 80.** Thiết kế lại bộ PID cho đối tượng $G_p(s) = \dfrac{4}{(s + 2)(s + 4)}$ với cặp cực trội cố định $p_{1,2} = -2 \pm j2$ bằng cách dời cực phụ từ $p_3 = -4$ ($2\times$) sang $p_3 = -10$ ($5\times$). Bộ thông số PID mới và lệnh MATLAB khai báo đúng bộ điều khiển sau thiết kế lại là:

A. $(K_p, K_i, K_d) = (4,\; 8,\; 0.5)$; `Gc = tf([0.5 4 8], [1 0])`.
B. $(K_p, K_i, K_d) = (10,\; 20,\; 2)$; `Gc = tf([2 10 20], [1 0])`.
C. $(K_p, K_i, K_d) = (10,\; 20,\; 2)$; `Gc = tf([2 10 20], [1])`.
D. $(K_p, K_i, K_d) = (10,\; 20,\; 2)$; `Gc = tf([10 20 2], [1 0])`.

---

## Dạng 9: Dạng chuẩn Bode, Độ dốc tiệm cận, Biên độ/Pha & Độ dự trữ GM/PM

### Phương pháp giải nhanh

- Bước 1 — Đưa hàm truyền về dạng chuẩn Bode: Rút mọi hằng số tự do để mỗi nhân tử bậc 1 có dạng $(1 + s/\omega_z)$ hoặc $(1 + s/\omega_p)$, thu được $G(s) = K\frac{s^m \prod (1 + s/\omega_{z_i})}{s^n \prod (1 + s/\omega_{p_j})}$. Đường tiệm cận ban đầu đi qua $(\omega = 1,\; 20\log_{10}|K|\text{ dB})$ với độ dốc $20(m - n)\text{ dB/dec}$.
- Bước 2 — Xác định độ dốc biên độ tiệm cận: Cộng dồn độ dốc của các nhân tử đã kích hoạt tại tần số xét ($s^N$: $+20N$; $1/s^N$: $-20N$; zero đơn: $+20$; cực đơn: $-20$; cặp zero phức: $+40$; cặp cực phức: $-40\text{ dB/dec}$).
- Bước 3 — Vẽ/tính pha tiệm cận: Nhân tử tích phân/vi phân cho pha hằng ($\pm 90^\circ N$). Mỗi nhân tử bậc 1 đóng góp đường dốc pha $\pm 45^\circ/\text{dec}$ trên $[\omega_c/10,\; 10\omega_c]$; nội suy bằng $\varphi(\omega_{\text{end}}) = \varphi(\omega_{\text{start}}) + \text{slope}\cdot\log_{10}(\omega_{\text{end}}/\omega_{\text{start}})$.
- Bước 4 — Đáp ứng xác lập hình sin & cộng hưởng bậc 2: Với $u(t) = X\sin(\omega t)$, ngõ ra là $y_{ss}(t) = X|G(j\omega)|\sin(\omega t + \angle G(j\omega))$. Hệ bậc 2 chuẩn có cộng hưởng khi $\zeta < 1/\sqrt{2}$ với $\omega_r = \omega_n\sqrt{1-2\zeta^2}$ và $M_r = \frac{1}{2\zeta\sqrt{1-\zeta^2}}$.
- Bước 5 — Tính độ dự trữ ổn định & đọc kết quả MATLAB: Tìm $\omega_{gc}$ từ $|G(j\omega_{gc})| = 1$ ($0\text{ dB}$) và $\omega_{pc}$ từ $\angle G(j\omega_{pc}) = -180^\circ$. Tính $\text{GM}_{\text{dB}} = -20\log_{10}|G(j\omega_{pc})|$ và $\text{PM} = 180^\circ + \angle G(j\omega_{gc})$. Với `[Gm, Pm, Wcg, Wcp] = margin(sys)`, lưu ý `Gm` ở dạng tuyến tính (cần `20*log10(Gm)`), `Wcg` $= \omega_{pc}$ và `Wcp` $= \omega_{gc}$.

### Bài giải mẫu

**Mẫu 9.1.** *(Trung bình)* Cho hàm truyền $G(s) = \frac{50(s+4)}{s(s+2)(s+20)}$. Sau khi đưa về dạng chuẩn Bode, hệ số $K$, biên độ tiệm cận tại $\omega = 1\text{ rad/s}$ và độ dốc biên độ trên khoảng tần số $4 < \omega < 20\text{ rad/s}$ lần lượt là:

A. $K = 50$, khoảng $33.98\text{ dB}$, độ dốc $-20\text{ dB/dec}$
B. $K = 5$, khoảng $13.98\text{ dB}$, độ dốc $-40\text{ dB/dec}$
C. $K = 5$, khoảng $13.98\text{ dB}$, độ dốc $0\text{ dB/dec}$
D. $K = 5$, khoảng $13.98\text{ dB}$, độ dốc $-20\text{ dB/dec}$

> **Lời giải mẫu:** 1. Chuyển về dạng chuẩn Bode bằng cách rút các tần số gãy $4, 2, 20$:
> $G(s) = \frac{50\cdot 4\,(1 + s/4)}{s\cdot 2\,(1 + s/2)\cdot 20\,(1 + s/20)} = \frac{5(1 + s/4)}{s(1 + s/2)(1 + s/20)}$.
> Do đó $K = 5$.
> 2. Đường tiệm cận ban đầu của $\frac{K}{s}$ đi qua điểm $(\omega = 1,\; 20\log_{10}5) \approx (1,\; 13.98\text{ dB})$ với độ dốc $-20\text{ dB/dec}$. Vì tần số gãy nhỏ nhất là $2 > 1$, biên độ tiệm cận tại $\omega = 1\text{ rad/s}$ chính là $13.98\text{ dB}$.
> 3. Biến thiên độ dốc theo các tần số gãy $\omega_{p1} = 2$, $\omega_z = 4$, $\omega_{p2} = 20$:
> - $\omega < 2$: $-20\text{ dB/dec}$ (do $1/s$)
> - $2 < \omega < 4$: $-20 - 20 = -40\text{ dB/dec}$
> - $4 < \omega < 20$: $-40 + 20 = -20\text{ dB/dec}$
> - $\omega > 20$: $-20 - 20 = -40\text{ dB/dec}$.
>
> **Đáp án: D**

**Mẫu 9.2.** *(Khó)* Cho hệ hở $G(s) = \frac{5}{s(s/8 + 1)^2}$. Xác định chính xác cặp tần số cắt $(\omega_{gc},\; \omega_{pc})$ và độ dự trữ biên, pha $(\text{GM}_{\text{dB}},\; \text{PM})$ của hệ:

A. $\omega_{gc} = 8\text{ rad/s},\; \omega_{pc} = 4\text{ rad/s},\; \text{GM} \approx 10.10\text{ dB},\; \text{PM} \approx 36.87^\circ$
B. $\omega_{gc} = 4\text{ rad/s},\; \omega_{pc} = 8\text{ rad/s},\; \text{GM} \approx 3.20\text{ dB},\; \text{PM} \approx 36.87^\circ$
C. $\omega_{gc} = 4\text{ rad/s},\; \omega_{pc} = 8\text{ rad/s},\; \text{GM} \approx 10.10\text{ dB},\; \text{PM} \approx 36.87^\circ$
D. $\omega_{gc} = 4\text{ rad/s},\; \omega_{pc} = 8\text{ rad/s},\; \text{GM} \approx 10.10\text{ dB},\; \text{PM} \approx 53.13^\circ$

> **Lời giải mẫu:** 1. Tần số cắt pha $\omega_{pc}$ (khi $\angle G(j\omega_{pc}) = -180^\circ$):
> $-90^\circ - 2\arctan(\omega_{pc}/8) = -180^\circ \implies \arctan(\omega_{pc}/8) = 45^\circ \implies \omega_{pc} = 8\text{ rad/s}$.
> 2. Độ dự trữ biên $\text{GM}$:
> $|G(j8)| = \frac{5}{8\big(1 + (8/8)^2\big)} = \frac{5}{16} = 0.3125 \implies \text{GM} = \frac{16}{5} = 3.2$.
> Đổi sang dB: $\text{GM}_{\text{dB}} = -20\log_{10}(0.3125) = 20\log_{10}(3.2) \approx 10.10\text{ dB}$.
> 3. Tần số cắt biên $\omega_{gc}$ (khi $|G(j\omega_{gc})| = 1$):
> $\frac{5}{\omega_{gc}(1 + \omega_{gc}^2/64)} = 1$. Thử $\omega_{gc} = 4$: $4(1 + 16/64) = 4\cdot 1.25 = 5$ (nghiệm duy nhất vì hàm mẫu tăng ngặt). Vậy $\omega_{gc} = 4\text{ rad/s}$.
> 4. Độ dự trữ pha $\text{PM}$:
> $\angle G(j4) = -90^\circ - 2\arctan(4/8) = -90^\circ - 53.13^\circ = -143.13^\circ$.
> $\text{PM} = 180^\circ + (-143.13^\circ) \approx 36.87^\circ$.
> Hệ ổn định và đạt chuẩn thực tế ($\text{GM} \ge 6\text{ dB}$ và $\text{PM} \ge 30^\circ\text{–}45^\circ$).
>
> **Đáp án: C**

### Bài tập tự luyện

**Câu 81.** Khi chuyển hàm truyền $G(s) = \frac{20(s+3)}{s(s+6)(s+10)}$ về dạng chuẩn Bode, giá trị hệ số khuếch đại $K$ và mức dB trên đường tiệm cận ban đầu tại $\omega = 1\text{ rad/s}$ là:

A. $K = 2$ và $6.02\text{ dB}$
B. $K = 1$ và $0\text{ dB}$
C. $K = 0.5$ và $-6.02\text{ dB}$
D. $K = 20$ và $26.02\text{ dB}$

**Câu 82.** Cho hàm truyền $G(s) = \frac{10(s+1)^2}{s(s+5)(s^2 + 8s + 100)}$. Độ dốc tiệm cận của biểu đồ biên độ Bode tại tần số $\omega = 20\text{ rad/s}$ là:

A. $0\text{ dB/dec}$
B. $-20\text{ dB/dec}$
C. $-40\text{ dB/dec}$
D. $-60\text{ dB/dec}$

**Câu 83.** Một hệ tuyến tính có hàm truyền $G(s) = \frac{10}{s + 4}$ nhận tín hiệu vào $u(t) = 2\sin(4t)$. Đáp ứng xác lập hình sin $y_{ss}(t)$ của hệ là:

A. $y_{ss}(t) \approx 3.54\sin(4t + 45^\circ)$
B. $y_{ss}(t) = 5.00\sin(4t - 45^\circ)$
C. $y_{ss}(t) \approx 1.77\sin(4t - 45^\circ)$
D. $y_{ss}(t) \approx 3.54\sin(4t - 45^\circ)$

**Câu 84.** Cho hệ thống bậc 1 có hàm truyền $G(s) = \dfrac{20}{s + 5}$. Độ lợi một chiều $\lvert G(0)\rvert$ (tính bằng dB), tần số băng thông $\omega_{BW}$ (rad/s, mức $-3\text{ dB}$ tức $0.707\lvert G(0)\rvert$) và góc pha tại $\omega_{BW}$ lần lượt là:

A. $12.04\text{ dB},\; 5\text{ rad/s},\; -45^\circ$.
B. $26.02\text{ dB},\; 5\text{ rad/s},\; -45^\circ$.
C. $12.04\text{ dB},\; 20\text{ rad/s},\; -45^\circ$.
D. $12.04\text{ dB},\; 5\text{ rad/s},\; -90^\circ$.

**Câu 85.** Cho hàm truyền $G(s) = \frac{10}{s(s+10)} = \frac{1}{s(1 + s/10)}$. Giá trị **pha tiệm cận** (asymptotic phase) trên biểu đồ Bode tại tần số $\omega = \sqrt{10}\text{ rad/s}$ là:

A. $-112.5^\circ$
B. $-90.0^\circ$
C. $-107.6^\circ$
D. $-135.0^\circ$

**Câu 86.** Cho hệ bậc 2 chuẩn $G(s) = \frac{100}{s^2 + 8s + 100}$. Tần số cộng hưởng $\omega_r$ và đỉnh cộng hưởng $M_r$ trên đáp ứng tần số lần lượt là:

A. $\omega_r \approx 8.25\text{ rad/s}$ và $M_r \approx 1.364$ ($2.70\text{ dB}$)
B. $\omega_r \approx 8.25\text{ rad/s}$ và $M_r = 1.250$ ($1.94\text{ dB}$)
C. $\omega_r \approx 9.17\text{ rad/s}$ và $M_r \approx 1.364$ ($2.70\text{ dB}$)
D. $\omega_r = 10.0\text{ rad/s}$ và $M_r \approx 1.364$ ($2.70\text{ dB}$)

**Câu 87.** Lệnh `[Gm, Pm, Wcg, Wcp] = margin(sys)` trong MATLAB trả về `Gm = 4.0`, `Pm = 38.5`, `Wcg = 6.2`, `Wcp = 2.8`. Nhận định nào sau đây diễn giải **đúng** kết quả trên?

A. $\text{GM} \approx 12.04\text{ dB}$ tại $\omega_{gc} = 6.2\text{ rad/s}$; $\text{PM} = 38.5^\circ$ tại $\omega_{pc} = 2.8\text{ rad/s}$ ($\angle G(j2.8) = -141.5^\circ$).
B. $\text{GM} \approx 12.04\text{ dB}$ tại $\omega_{pc} = 6.2\text{ rad/s}$; $\text{PM} = 38.5^\circ$ tại $\omega_{gc} = 2.8\text{ rad/s}$ ($\angle G(j2.8) = -218.5^\circ$).
C. $\text{GM} = 4.0\text{ dB}$ tại $\omega_{pc} = 6.2\text{ rad/s}$; $\text{PM} = 38.5^\circ$ tại $\omega_{gc} = 2.8\text{ rad/s}$ ($\angle G(j2.8) = -141.5^\circ$).
D. $\text{GM} \approx 12.04\text{ dB}$ tại $\omega_{pc} = 6.2\text{ rad/s}$; $\text{PM} = 38.5^\circ$ tại $\omega_{gc} = 2.8\text{ rad/s}$ ($\angle G(j2.8) = -141.5^\circ$).

**Câu 88.** Cho hàm truyền dạng chuẩn Bode $G(s) = \dfrac{100(1 + s/5)}{s(1 + s/2)(1 + s/20)}$. Áp dụng quy tắc độ dốc từng đoạn $\Delta\text{dB} = \text{slope}\cdot\log_{10}(\omega_2/\omega_1)$, cặp giá trị **biên độ tiệm cận** tại $\omega = 5\text{ rad/s}$ và $\omega = 20\text{ rad/s}$ lần lượt gần nhất với:

A. $12.0\text{ dB}$ và $0.0\text{ dB}$.
B. $18.1\text{ dB}$ và $12.0\text{ dB}$.
C. $24.1\text{ dB}$ và $6.0\text{ dB}$.
D. $18.1\text{ dB}$ và $6.0\text{ dB}$.

**Câu 89.** Cho hệ vòng hở $G(s) = \dfrac{K}{s(1 + s/4)^2}$ ($K > 0$). Tần số cắt pha $\omega_{pc}$, độ lợi tối đa $K_{\max}$ ở biên ổn định ($\text{GM} = 0\text{ dB}$) và giá trị $K$ cần chọn để đạt đúng độ dự trữ biên $\text{GM} = 6\text{ dB}$ ($10^{6/20} \approx 1.9953$) lần lượt là:

A. $\omega_{pc} = 2\text{ rad/s},\; K_{\max} = 8.00,\; K \approx 4.01$.
B. $\omega_{pc} = 4\text{ rad/s},\; K_{\max} = 5.66,\; K \approx 2.83$.
C. $\omega_{pc} = 4\text{ rad/s},\; K_{\max} = 8.00,\; K \approx 4.01$.
D. $\omega_{pc} = 4\text{ rad/s},\; K_{\max} = 8.00,\; K \approx 1.33$.

**Câu 90.** Cho hàm truyền có hệ số khuếch đại âm $G(s) = \dfrac{-5(1 + s/2)}{1 + s/20}$. Tại tần số $\omega = 4\text{ rad/s}$, giá trị biên độ chính xác $\lvert G(j4)\rvert$ (dB), góc pha chính xác $\angle G(j4)$ và nhận xét so với trường hợp $K = +5$ là:

A. $20.80\text{ dB},\; -127.87^\circ$, biên độ không đổi và pha dịch thêm $-180^\circ$.
B. $13.98\text{ dB},\; -127.87^\circ$, biên độ không đổi và pha dịch thêm $-180^\circ$.
C. $20.80\text{ dB},\; -135.00^\circ$, biên độ không đổi và pha dịch thêm $-90^\circ$.
D. $20.80\text{ dB},\; +52.13^\circ$, biên độ tăng thêm $6\text{ dB}$ và pha không đổi.

---

## Dạng 10: Cảm biến, Cầu Wheatstone, Hiệu chuẩn, Lọc RC, Lấy mẫu & ADC

### Phương pháp giải nhanh

- Xác định đại lượng vật lý cần đo, chuẩn tín hiệu ngõ ra (như vòng dòng $4\text{–}20\text{ mA}$, xung encoder $\times 4$, điện trở NTC/Pt100) và đổi toàn bộ đại lượng về đơn vị SI chuẩn (đặc biệt nhiệt độ $T$ của mô hình NTC $\beta$ bắt buộc đổi sang Kelvin: $T[\text{K}] = T[^\circ\text{C}] + 273.15$).
- Nếu có hiệu chuẩn 2 điểm $(y_1, x_1)$ và $(y_2, x_2)$, tính hệ số $G = (x_2 - x_1)/(y_2 - y_1)$ rồi suy ra $x = x_1 + G(y - y_1)$. Nếu kết hợp nhiều sai số độc lập, dùng tổng bình phương căn bậc hai (RSS): $e_{tot} = \sqrt{e_1^2 + e_2^2 + \dots}$.
- Với mạch cầu Wheatstone ($R_1$ trên-trái, $R_2$ dưới-trái, $R_3$ trên-phải, $R_4$ dưới-phải), kiểm tra cân bằng theo $R_1 R_4 = R_2 R_3$; khi $\Delta R \ll R$, dùng xấp xỉ tuyến tính tương ứng (quarter: $V_s\Delta R/(4R)$, half: $V_s\Delta R/(2R)$, full: $V_s\Delta R/R$) rồi nhân độ lợi INA $G = 1 + 2R/R_g$.
- Với khâu lọc thông thấp RC, tính $f_c = 1/(2\pi RC)$ và hệ số biên độ $|G(f)| = 1/\sqrt{1 + (f/f_c)^2}$. Khi lấy mẫu ở tần số $f_s$, kiểm tra điều kiện Nyquist $f_s > 2f_{max}$; nếu $f > f_s/2$, tính tần số hiện tượng chồng phổ $f_a = |f - n f_s|$ với $n = \operatorname{round}(f/f_s)$.
- Với bộ ADC $N$-bit có điện áp tham chiếu $V_{ref}$, dùng nghiêm ngặt mẫu số $2^N$: bước lượng tử $q = V_{ref}/2^N$, sai số lượng tử cực đại $|e_q| \le q/2$, sai số hiệu dụng $e_{rms} = q/\sqrt{12}$, và tỷ số tín hiệu trên nhiễu $\text{SNR} = 6.02N + 1.76\text{ dB}$.

### Bài giải mẫu

**Mẫu 10.1.** *(Trung bình)* Một cảm biến biến dạng mắc theo cấu hình cầu Wheatstone một phần tư (quarter-bridge) gồm các điện trở danh định $R = 120\,\Omega$, điện áp kích thích $V_s = 5\text{ V}$. Khi chịu lực, điện trở nhánh cảm biến thay đổi $\Delta R = 0.96\,\Omega$. Tín hiệu vi sai từ cầu được đưa vào mạch khuếch đại đo lường INA 3 op-amp có $R_{\text{INA}} = 10\text{ k}\Omega$ và $R_g = 1\text{ k}\Omega$. Tính điện áp ngõ ra $V_{out}$ của mạch INA.

A. $420\text{ mV}$
B. $840\text{ mV}$
C. $210\text{ mV}$
D. $110\text{ mV}$

> **Lời giải mẫu:** Bước 1: Vì $\Delta R / R = 0.96 / 120 = 0.008 \ll 1$, áp dụng công thức tuyến tính hóa cho cầu Wheatstone quarter-bridge:
>
> $$
> V_b = \frac{V_s \Delta R}{4R} = \frac{5 \times 0.96}{4 \times 120} = 0.010\text{ V} = 10\text{ mV}
> $$
>
> Bước 2: Tính hệ số khuếch đại của mạch INA 3 op-amp:
>
> $$
> G = 1 + \frac{2R_{\text{INA}}}{R_g} = 1 + \frac{2 \times 10}{1} = 21
> $$
>
> Bước 3: Điện áp ngõ ra của mạch INA:
>
> $$
> V_{out} = G \cdot V_b = 21 \times 10\text{ mV} = 210\text{ mV}
> $$
>
> **Đáp án: C**

**Mẫu 10.2.** *(Trung bình)* Một tín hiệu cảm biến trước khi đưa vào bộ ADC lấy mẫu ở tần số $f_s = 1000\text{ Hz}$ được đi qua mạch lọc thông thấp RC có $R = 1\text{ k}\Omega$ và $C = 1\,\mu\text{F}$. Giả sử xuất hiện thành phần nhiễu hình sin tần số $f = 850\text{ Hz}$. Lần lượt xác định tần số cắt $f_c$, hệ số biên độ $|G(f)|$ của bộ lọc tại $850\text{ Hz}$ và tần số biểu kiến (aliasing) $f_a$ sau khi lấy mẫu.

A. $f_c = 159.2\text{ Hz};\ |G(f)| = 0.158;\ f_a = 150\text{ Hz}$
B. $f_c = 159.2\text{ Hz};\ |G(f)| = 0.184;\ f_a = 350\text{ Hz}$
C. $f_c = 159.2\text{ Hz};\ |G(f)| = 0.184;\ f_a = 150\text{ Hz}$
D. $f_c = 1000\text{ Hz};\ |G(f)| = 0.762;\ f_a = 150\text{ Hz}$

> **Lời giải mẫu:** Bước 1: Hằng số thời gian và tần số cắt của mạch lọc RC:
>
> $$
> \tau = RC = 1000 \times 10^{-6} = 10^{-3}\text{ s}
> $$
>
> $$
> f_c = \frac{1}{2\pi RC} = \frac{1}{2\pi \times 10^{-3}} \approx 159.15\text{ Hz}
> $$
>
> Bước 2: Hệ số biên độ của bộ lọc thông thấp tại $f = 850\text{ Hz}$:
>
> $$
> |G(850)| = \frac{1}{\sqrt{1 + (f/f_c)^2}} = \frac{1}{\sqrt{1 + (850/159.15)^2}} \approx 0.184
> $$
>
> Bước 3: Vì $f = 850\text{ Hz} > f_N = f_s/2 = 500\text{ Hz}$, xảy ra hiện tượng chồng phổ. Chọn $n = \operatorname{round}(850/1000) = 1$:
>
> $$
> f_a = |f - n f_s| = |850 - 1 \times 1000| = 150\text{ Hz}
> $$
>
> **Đáp án: C**

### Bài tập tự luyện

**Câu 91.** Một cảm biến áp suất có dải đo $0\text{–}10\text{ bar}$ xuất tín hiệu chuẩn vòng dòng $4\text{–}20\text{ mA}$, được đưa qua điện trở đo chính xác $R = 250\,\Omega$ để chuyển thành điện áp cho ADC. Khi áp suất thực tế đạt $6.25\text{ bar}$, giá trị dòng điện $I$ và điện áp $V$ trên điện trở $R$ là bao nhiêu?

A. $I = 14.0\text{ mA};\ V = 3.500\text{ V}$
B. $I = 12.5\text{ mA};\ V = 3.125\text{ V}$
C. $I = 14.0\text{ mA};\ V = 3.125\text{ V}$
D. $I = 10.0\text{ mA};\ V = 2.500\text{ V}$

**Câu 92.** Một encoder tương đối có thông số $\text{PPR} = 500$ xung/vòng được giải mã ở chế độ $\times 4$ (đếm cả cạnh lên và cạnh xuống trên hai kênh A, B). Trong chu kỳ lấy mẫu $T = 0.05\text{ s}$, bộ đếm ghi nhận $\Delta N = 250$ xung. Độ phân giải góc $\Delta\theta$ và vận tốc góc $\omega$ của trục động cơ lần lượt là:

A. $\Delta\theta = 0.18^\circ;\ \omega = 0.79\text{ rad/s}$
B. $\Delta\theta = 0.18^\circ;\ \omega = 2.50\text{ rad/s}$
C. $\Delta\theta = 0.18^\circ;\ \omega = 15.71\text{ rad/s}$
D. $\Delta\theta = 0.72^\circ;\ \omega = 62.83\text{ rad/s}$

**Câu 93.** Trong quy trình hiệu chuẩn 2 điểm cho một cảm biến nhiệt độ có đáp ứng tuyến tính, hai điểm chuẩn ghi nhận được là: tại $x_1 = 0^\circ\text{C}$ cảm biến đọc $y_1 = 0.50\text{ V}$, tại $x_2 = 100^\circ\text{C}$ cảm biến đọc $y_2 = 4.50\text{ V}$. Khi vận hành, điện áp đo được là $y = 2.90\text{ V}$. Nhiệt độ thực $x$ sau hiệu chuẩn bằng:

A. $x = 64.4^\circ\text{C}$
B. $x = 58.0^\circ\text{C}$
C. $x = 72.5^\circ\text{C}$
D. $x = 60.0^\circ\text{C}$

**Câu 94.** Một chuỗi đo lường gồm ba khâu mắc nối tiếp có các sai số độc lập lần lượt là: cảm biến $e_1 = 0.6\%\text{ FS}$, mạch khuếch đại $e_2 = 0.8\%\text{ FS}$, và bộ ADC $e_3 = 0.5\%\text{ FS}$. Sai số tổng cộng theo phương pháp lan truyền RSS ($e_{tot}$) và sai số trường hợp xấu nhất ($e_{wc}$) lần lượt bằng:

A. $e_{tot} \approx 1.00\%\text{ FS};\ e_{wc} = 1.90\%\text{ FS}$
B. $e_{tot} \approx 1.25\%\text{ FS};\ e_{wc} = 1.90\%\text{ FS}$
C. $e_{tot} \approx 1.12\%\text{ FS};\ e_{wc} = 1.90\%\text{ FS}$
D. $e_{tot} \approx 1.90\%\text{ FS};\ e_{wc} = 1.12\%\text{ FS}$

**Câu 95.** Cho cầu Wheatstone có sơ đồ: nhánh trái gồm $R_1$ (phía trên) và $R_2$ (phía dưới); nhánh phải gồm $R_3$ (phía trên) và $R_4$ (phía dưới). Biết $R_1 = 120\,\Omega$, $R_2 = 180\,\Omega$, và $R_3 = 200\,\Omega$. Giá trị $R_4$ để cầu ở trạng thái cân bằng (điện áp ngõ ra giữa hai điểm giữa bằng $0$) là:

A. $R_4 = 140.0\,\Omega$
B. $R_4 = 133.3\,\Omega$
C. $R_4 = 300.0\,\Omega$
D. $R_4 = 108.0\,\Omega$

**Câu 96.** Một bộ chuyển đổi ADC độ phân giải $N = 8$ bit hoạt động với điện áp tham chiếu $V_{ref} = 5.12\text{ V}$. Xác định bước lượng tử $q$, biên độ sai số lượng tử cực đại $|e_q|_{max}$, và tỷ số tín hiệu trên nhiễu lý tưởng $\text{SNR}$.

A. $q = 20.00\text{ mV};\ |e_q|_{max} = 10.00\text{ mV};\ \text{SNR} = 49.92\text{ dB}$
B. $q = 20.00\text{ mV};\ |e_q|_{max} = 20.00\text{ mV};\ \text{SNR} = 48.16\text{ dB}$
C. $q = 20.00\text{ mV};\ |e_q|_{max} = 10.00\text{ mV};\ \text{SNR} = 48.16\text{ dB}$
D. $q = 20.08\text{ mV};\ |e_q|_{max} = 10.04\text{ mV};\ \text{SNR} = 49.92\text{ dB}$

**Câu 97.** Một nhiệt điện trở NTC ($R_0 = 10\text{ k}\Omega$ tại $25^\circ\text{C}$, $\beta = 3950\text{ K}$) và một cảm biến RTD Pt100 ($R_{0,\text{Pt}} = 100\,\Omega$ tại $0^\circ\text{C}$, $\alpha = 0.00385/^\circ\text{C}$) cùng đặt trong môi trường ở nhiệt độ $T = 50^\circ\text{C}$. Giá trị điện trở của NTC và Pt100 lần lượt gần nhất với:

A. $R_{\text{NTC}} \approx 4.91\times 10^{-31}\,\Omega;\ R_{\text{Pt}} = 119.25\,\Omega$
B. $R_{\text{NTC}} \approx 3.59\text{ k}\Omega;\ R_{\text{Pt}} = 109.63\,\Omega$
C. $R_{\text{NTC}} \approx 3.59\text{ k}\Omega;\ R_{\text{Pt}} = 119.25\,\Omega$
D. $R_{\text{NTC}} \approx 27.87\text{ k}\Omega;\ R_{\text{Pt}} = 119.25\,\Omega$

**Câu 98.** Một cảm biến siêu âm HC-SR04 hoạt động ở nhiệt độ phòng $T = 30^\circ\text{C}$ đo được độ rộng xung phản hồi (Echo, thời gian đi và về) là $t = 2900\,\mu\text{s}$. Sử dụng mô hình vận tốc âm thanh có bù nhiệt $c = 331.3 + 0.606T$ (m/s), hãy tính vận tốc âm thanh $c$, khoảng cách thực tế $d$ và độ lệch $\Delta d = d - d_{\text{gần đúng}}$ so với công thức ước lượng $d_{\text{gần đúng}} = t[\mu\text{s}]/58.0$ (cm).

A. $c = 349.48\text{ m/s}$, $d = 101.35\text{ cm}$, $\Delta d = +51.35\text{ cm}$
B. $c = 343.42\text{ m/s}$, $d = 49.80\text{ cm}$, $\Delta d = -0.20\text{ cm}$
C. $c = 313.12\text{ m/s}$, $d = 45.40\text{ cm}$, $\Delta d = -4.60\text{ cm}$
D. $c = 349.48\text{ m/s}$, $d = 50.67\text{ cm}$, $\Delta d = +0.67\text{ cm}$

**Câu 99.** Một mạch khuếch đại không đảo (non-inverting amplifier) dùng op-amp có tích độ lợi–băng thông $\text{GBW} = 1\text{ MHz}$, điện trở $R_i = 2\text{ k}\Omega$ và yêu cầu độ lợi điện áp vòng kín $G = 25$. Ngoài ra, xét riêng một cầu phân áp gồm $R_1 = R_2 = 10\text{ k}\Omega$ cấp bởi nguồn $V_s = 10\text{ V}$ được nối trực tiếp vào tải $R_L = 10\text{ k}\Omega$ (không có mạch đệm). Bộ giá trị $(R_f,\; f_{-3\text{dB}},\; V_{\text{tải}})$ lần lượt là bao nhiêu?

A. $R_f = 50.0\text{ k}\Omega$, $f_{-3\text{dB}} = 40.0\text{ kHz}$, $V_{\text{tải}} = 3.33\text{ V}$
B. $R_f = 48.0\text{ k}\Omega$, $f_{-3\text{dB}} = 40.0\text{ kHz}$, $V_{\text{tải}} = 3.33\text{ V}$
C. $R_f = 50.0\text{ k}\Omega$, $f_{-3\text{dB}} = 25.0\text{ kHz}$, $V_{\text{tải}} = 6.67\text{ V}$
D. $R_f = 48.0\text{ k}\Omega$, $f_{-3\text{dB}} = 40.0\text{ kHz}$, $V_{\text{tải}} = 5.00\text{ V}$

**Câu 100.** Một tín hiệu cảm biến dải đo $0\text{–}5\text{ V}$ cần độ phân giải ADC không lớn hơn $1.5\text{ mV}$, sau đó đi qua bộ lọc số bậc 1 $y[k] = y[k-1] + \alpha(x[k] - y[k-1])$ với chu kỳ lấy mẫu $T = 0.01\text{ s}$ và hằng số thời gian $\tau = 0.04\text{ s}$. Tính số bit tối thiểu $N$ của bộ ADC, sai số lượng tử hiệu dụng $e_{rms} = q/\sqrt{12}$ và ngõ ra $y[2]$ biết $y[0] = 0$, $x[1] = 10$, $x[2] = 10$.

A. $N = 12\text{ bit}$, $e_{rms} = 0.352\text{ mV}$, $y[2] = 3.60$
B. $N = 12\text{ bit}$, $e_{rms} = 0.610\text{ mV}$, $y[2] = 3.60$
C. $N = 12\text{ bit}$, $e_{rms} = 0.352\text{ mV}$, $y[2] = 4.38$
D. $N = 11\text{ bit}$, $e_{rms} = 0.705\text{ mV}$, $y[2] = 3.60$

---

## Dạng 11: Cơ cấu chấp hành, PWM, MOSFET & DAC

### Phương pháp giải nhanh

- Với động cơ DC kích từ độc lập (trong hệ SI có $k_e = k_t = k$), xác định tốc độ không tải $\omega_0 = V/k_e$, mô-men kẹt $T_{stall} = k_t V/R$, tốc độ làm việc theo tải $\omega = \omega_0(1 - T/T_{stall})$ và hằng số thời gian cơ $\tau_m = JR/k^2$.
- Với cơ cấu truyền động cơ khí (hộp giảm tốc tỉ số $n$, hiệu suất $\eta_g$), dùng $\omega_{out} = \omega/n$ và $T_{out} = n\eta_g T$; với động cơ bước dùng $\theta_s = 360^\circ/(\text{steps/rev})$ và $n[\text{rpm}] = 60 f_p \theta_s/360^\circ$; với RC servo ($50\text{ Hz}/20\text{ ms}$) dùng $\theta = 180^\circ(t - 1\text{ ms})/1\text{ ms}$.
- Với xi-lanh khí nén/thủy lực và nhiệt/Peltier, luôn quy đổi đơn vị về SI ($1\text{ bar} = 10^5\text{ Pa}$, $1\text{ cm}^2 = 10^{-4}\text{ m}^2$, $1\text{ L/min} = 10^{-3}/60\text{ m}^3/\text{s}$) rồi áp dụng $F = pA$, $v = Q/A$, $P = pQ$; với Peltier dùng $Q_c = \text{COP}\cdot P_{el}$ và $Q_h = Q_c + P_{el}$.
- Với tầng công suất PWM điều khiển tải cảm ($L$) ở tần số $f$ và hệ số chu kỳ $D$: tính điện áp trung bình $V_{avg} = DV_s$, độ gợn dòng $\Delta I = (1-D)DV_s/(fL)$, tổn hao dẫn MOSFET $P_M = DI^2 R_{DS(on)}$ và tổn hao diode hồi tiếp $P_D = V_F I(1-D)$.
- Với bộ DAC $N$-bit dùng nghiêm ngặt $2^N$: $\text{LSB} = V_{ref}/2^N$ và $V_{out} = V_{ref} D/2^N$; với mạch DAC PWM kết hợp lọc RC, tính $V_{out} = DV_s$, thời gian xác lập $t_s \approx 4RC$ và độ gợn $\Delta V \approx D(1-D)V_s/(fRC)$.

### Bài giải mẫu

**Mẫu 11.1.** *(Trung bình)* Một động cơ DC nam châm vĩnh cửu có điện trở phần ứng $R = 2\,\Omega$, hằng số động cơ trong hệ SI là $k_e = k_t = k = 0.4\text{ V}\cdot\text{s/rad}$ (hay $\text{N}\cdot\text{m/A}$), mô-men quán tính rotor $J = 2\times 10^{-3}\text{ kg}\cdot\text{m}^2$ (bỏ qua ma sát nhớt). Khi cấp điện áp $V = 24\text{ V}$ và động cơ mang mô-men tải $T = 1.2\text{ N}\cdot\text{m}$, xác định tốc độ không tải $\omega_0$, tốc độ làm việc $\omega(T)$ và hằng số thời gian cơ $\tau_m$.

A. $\omega_0 = 60\text{ rad/s};\ \omega = 45\text{ rad/s};\ \tau_m = 25\text{ ms}$
B. $\omega_0 = 48\text{ rad/s};\ \omega = 36\text{ rad/s};\ \tau_m = 25\text{ ms}$
C. $\omega_0 = 60\text{ rad/s};\ \omega = 45\text{ rad/s};\ \tau_m = 10\text{ ms}$
D. $\omega_0 = 60\text{ rad/s};\ \omega = 15\text{ rad/s};\ \tau_m = 25\text{ ms}$

> **Lời giải mẫu:** Bước 1: Tính tốc độ không tải và mô-men kẹt:
>
> $$
> \omega_0 = \frac{V}{k_e} = \frac{24}{0.4} = 60\text{ rad/s}
> $$
>
> $$
> T_{stall} = \frac{k_t V}{R} = \frac{0.4 \times 24}{2} = 4.8\text{ N}\cdot\text{m}
> $$
>
> Bước 2: Tốc độ quay khi chịu tải $T = 1.2\text{ N}\cdot\text{m}$:
>
> $$
> \omega(1.2) = \omega_0\left(1 - \frac{T}{T_{stall}}\right) = 60\left(1 - \frac{1.2}{4.8}\right) = 45\text{ rad/s}
> $$
>
> Bước 3: Hằng số thời gian cơ (bậc 1):
>
> $$
> \tau_m = \frac{JR}{k^2} = \frac{2\times 10^{-3} \times 2}{0.4^2} = 0.025\text{ s} = 25\text{ ms}
> $$
>
> **Đáp án: A**

**Mẫu 11.2.** *(Trung bình)* Một động cơ DC có độ tự cảm $L = 1.2\text{ mH}$ được cấp nguồn $V_s = 24\text{ V}$ qua mạch điều chế PWM tần số $f = 20\text{ kHz}$, hệ số chu kỳ $D = 0.4$, dòng điện tải trung bình $I = 5\text{ A}$. Biết MOSFET có $R_{DS(on)} = 0.04\,\Omega$ và diode hồi tiếp (flyback) có sụt áp thuận $V_F = 0.8\text{ V}$. Xác định tổn hao dẫn trên MOSFET $P_M$, tổn hao trên diode $P_D$ và độ gợn dòng $\Delta I$.

A. $P_M = 1.00\text{ W};\ P_D = 4.00\text{ W};\ \Delta I = 0.24\text{ A}$
B. $P_M = 0.40\text{ W};\ P_D = 2.40\text{ W};\ \Delta I = 0.24\text{ A}$
C. $P_M = 0.40\text{ W};\ P_D = 1.60\text{ W};\ \Delta I = 0.24\text{ A}$
D. $P_M = 0.40\text{ W};\ P_D = 4.00\text{ W};\ \Delta I = 0.60\text{ A}$

> **Lời giải mẫu:** Bước 1: Tổn hao dẫn trên MOSFET khi dẫn trong thời gian $D\cdot T$:
>
> $$
> P_M = D I^2 R_{DS(on)} = 0.4 \times 5^2 \times 0.04 = 0.40\text{ W}
> $$
>
> Bước 2: Tổn hao trên diode hồi tiếp khi dẫn trong thời gian $(1 - D)\cdot T$:
>
> $$
> P_D = V_F I (1 - D) = 0.8 \times 5 \times (1 - 0.4) = 2.40\text{ W}
> $$
>
> Bước 3: Độ gợn dòng điện qua tải cảm ($L = 1.2 \times 10^{-3}\text{ H}$, $f = 2\times 10^4\text{ Hz}$):
>
> $$
> \Delta I = \frac{(1 - D)D V_s}{fL} = \frac{0.6 \times 0.4 \times 24}{20000 \times 0.0012} = 0.24\text{ A}
> $$
>
> **Đáp án: B**

### Bài tập tự luyện

**Câu 101.** Một động cơ quay với tốc độ góc $\omega = 150\text{ rad/s}$ và sinh mô-men $T = 0.5\text{ N}\cdot\text{m}$, được nối với hộp giảm tốc có tỉ số truyền $n = 10$ và hiệu suất truyền động $\eta_g = 0.85$. Tốc độ $\omega_{out}$ và mô-men $T_{out}$ ở trục ngõ ra lần lượt bằng:

A. $\omega_{out} = 15\text{ rad/s};\ T_{out} = 5.00\text{ N}\cdot\text{m}$
B. $\omega_{out} = 15\text{ rad/s};\ T_{out} = 5.88\text{ N}\cdot\text{m}$
C. $\omega_{out} = 1500\text{ rad/s};\ T_{out} = 0.0425\text{ N}\cdot\text{m}$
D. $\omega_{out} = 15\text{ rad/s};\ T_{out} = 4.25\text{ N}\cdot\text{m}$

**Câu 102.** Một động cơ bước loại $200\text{ bước/vòng}$ vận hành ở chế độ bước đầy (full-step) và nhận chuỗi xung kích tần số $f_p = 500\text{ Hz}$. Góc bước $\theta_s$ và tốc độ quay $n$ (rpm) của động cơ bằng:

A. $\theta_s = 3.6^\circ;\ n = 300\text{ rpm}$
B. $\theta_s = 1.8^\circ;\ n = 150\text{ rpm}$
C. $\theta_s = 1.8^\circ;\ n = 2.5\text{ rpm}$
D. $\theta_s = 0.9^\circ;\ n = 75\text{ rpm}$

**Câu 103.** Một động cơ RC servo tiêu chuẩn nhận tín hiệu PWM tần số $50\text{ Hz}$ (chu kỳ $20\text{ ms}$), trong đó độ rộng xung $1.0\text{ ms}$ ứng với $0^\circ$ và $2.0\text{ ms}$ ứng với $180^\circ$. Để quay trục servo đến góc $\theta = 135^\circ$, độ rộng xung $t$ và hệ số chu kỳ $D$ cần cấp là:

A. $t = 1.35\text{ ms};\ D = 6.75\%$
B. $t = 1.75\text{ ms};\ D = 17.5\%$
C. $t = 1.50\text{ ms};\ D = 7.50\%$
D. $t = 1.75\text{ ms};\ D = 8.75\%$

**Câu 104.** Một module làm lạnh nhiệt điện Peltier có hệ số hiệu quả $\text{COP} = 0.6$ được cấp công suất điện $P_{el} = 50\text{ W}$. Công suất nhiệt hút vào ở mặt lạnh $Q_c$ và công suất nhiệt tối thiểu cần tản ở mặt nóng $Q_h$ lần lượt bằng:

A. $Q_c = 30.0\text{ W};\ Q_h = 80.0\text{ W}$
B. $Q_c = 30.0\text{ W};\ Q_h = 20.0\text{ W}$
C. $Q_c = 30.0\text{ W};\ Q_h = 30.0\text{ W}$
D. $Q_c = 83.3\text{ W};\ Q_h = 133.3\text{ W}$

**Câu 105.** Một bộ DAC độ phân giải $N = 4$ bit có điện áp tham chiếu $V_{ref} = 4.80\text{ V}$. Khi nhận mã số đầu vào $D = 10$, bước lượng tử $\text{LSB}$ và điện áp ngõ ra $V_{out}$ lần lượt là:

A. $\text{LSB} = 0.320\text{ V};\ V_{out} = 3.20\text{ V}$
B. $\text{LSB} = 0.300\text{ V};\ V_{out} = 3.00\text{ V}$
C. $\text{LSB} = 0.240\text{ V};\ V_{out} = 2.40\text{ V}$
D. $\text{LSB} = 0.300\text{ V};\ V_{out} = 2.70\text{ V}$

**Câu 106.** Một xi-lanh thủy lực tác động đơn có diện tích mặt piston $A = 20\text{ cm}^2$, làm việc với dầu thủy lực ở áp suất $p = 150\text{ bar}$ và lưu lượng cấp $Q = 12\text{ L/min}$. Bỏ qua ma sát, tính lực đẩy $F$, vận tốc piston $v$ và công suất thủy lực $P$.

A. $F = 3.0\text{ kN};\ v = 0.1\text{ m/s};\ P = 0.3\text{ kW}$
B. $F = 30\text{ kN};\ v = 0.1\text{ m/s};\ P = 3.0\text{ kW}$
C. $F = 300\text{ kN};\ v = 0.1\text{ m/s};\ P = 30\text{ kW}$
D. $F = 30\text{ kN};\ v = 6.0\text{ m/s};\ P = 180\text{ kW}$

**Câu 107.** Một mạch DAC dùng tín hiệu PWM biên độ $V_s = 5\text{ V}$, tần số $f = 10\text{ kHz}$, hệ số chu kỳ $D = 0.5$ đi qua khâu lọc RC gồm $R = 10\text{ k}\Omega$ và $C = 0.1\,\mu\text{F}$. Tính điện áp ngõ ra trung bình $V_{out}$, thời gian xác lập $t_s \approx 4RC$ và biên độ gợn áp xấp xỉ $\Delta V$.

A. $V_{out} = 2.50\text{ V};\ t_s = 4.0\text{ ms};\ \Delta V = 250\text{ mV}$
B. $V_{out} = 2.50\text{ V};\ t_s = 4.0\text{ ms};\ \Delta V = 125\text{ mV}$
C. $V_{out} = 2.50\text{ V};\ t_s = 4.0\text{ ms};\ \Delta V = 500\text{ mV}$
D. $V_{out} = 2.50\text{ V};\ t_s = 1.0\text{ ms};\ \Delta V = 125\text{ mV}$

**Câu 108.** Một cơ cấu tời nâng tải có khối lượng $m = 50\text{ kg}$ lên đều với vận tốc $v = 0.4\text{ m/s}$ (lấy $g = 9.81\text{ m/s}^2$), hiệu suất cơ khí tổng của động cơ và hộp giảm tốc là $\eta = 0.80$. Hãy xác định công suất cơ hữu ích $P_{out}$, công suất điện đầu vào $P_{in}$ và công suất danh định tối thiểu $P_{\text{đm}}$ cần chọn khi áp dụng hệ số dự phòng $+40\%$.

A. $P_{out} = 196.20\text{ W}$, $P_{in} = 196.20\text{ W}$, $P_{\text{đm}} = 274.68\text{ W}$
B. $P_{out} = 196.20\text{ W}$, $P_{in} = 156.96\text{ W}$, $P_{\text{đm}} = 219.74\text{ W}$
C. $P_{out} = 196.20\text{ W}$, $P_{in} = 245.25\text{ W}$, $P_{\text{đm}} = 245.25\text{ W}$
D. $P_{out} = 196.20\text{ W}$, $P_{in} = 245.25\text{ W}$, $P_{\text{đm}} = 343.35\text{ W}$

**Câu 109.** Một động cơ bước loại $200\text{ bước/vòng}$ vận hành ở chế độ vi bước $1/8$ (microstepping) cần quay chính xác một góc $\theta = 90^\circ$ khi được cấp chuỗi xung điều khiển có tần số $f_p = 3200\text{ Hz}$. Hãy tính góc mỗi vi bước $\theta_s$, số xung $N_p$ cần phát và tốc độ quay tương ứng $n$ (rpm) của trục động cơ.

A. $\theta_s = 0.450^\circ$, $N_p = 200\text{ xung}$, $n = 240\text{ rpm}$
B. $\theta_s = 1.800^\circ$, $N_p = 50\text{ xung}$, $n = 960\text{ rpm}$
C. $\theta_s = 0.225^\circ$, $N_p = 400\text{ xung}$, $n = 2\text{ rpm}$
D. $\theta_s = 0.225^\circ$, $N_p = 400\text{ xung}$, $n = 120\text{ rpm}$

**Câu 110.** Thực hiện hai tính toán thiết kế mạch chấp hành và chuyển đổi tín hiệu sau: (a) Một transistor BJT điều khiển tải có dòng $I_C = 1.0\text{ A}$, hệ số khuếch đại dòng cưỡng bức $\beta_f = 50$, điện áp ngõ ra chân vi điều khiển $V_{pin} = 5.0\text{ V}$ và $V_{BE} = 0.7\text{ V}$ — tính điện trở cực B cực đại $R_{B,\max}$ để BJT dẫn bão hòa; (b) Một bộ DAC bậc thang R-2R 3-bit có $V_{ref} = 8.0\text{ V}$ nhận mã nhị phân `101` ($b_2 = 1, b_1 = 0, b_0 = 1$) — tính điện áp ngõ ra $V_{out}$.

A. $R_{B,\max} = 250\,\Omega$, $V_{out} = 5.00\text{ V}$
B. $R_{B,\max} = 215\,\Omega$, $V_{out} = 5.71\text{ V}$
C. $R_{B,\max} = 215\,\Omega$, $V_{out} = 5.00\text{ V}$
D. $R_{B,\max} = 215\,\Omega$, $V_{out} = 3.00\text{ V}$

---

## Dạng 12: Điều khiển nhị phân có trễ Hysteresis & Ngưỡng Schmitt Trigger

### Phương pháp giải nhanh

- Xác định hai ngưỡng chuyển mạch $y_L = r - \delta$, $y_H = r + \delta$ và bề rộng dải trễ $W = 2\delta$; trong dải $[y_L, y_H]$ ngõ ra giữ nguyên trạng thái trước đó.
- Với mô hình tốc độ tăng/giảm tuyến tính ($a, b$), tính $t_{on} = W/a$, $t_{off} = W/b$, chu kỳ $T = W(1/a + 1/b)$. Khi tính tuổi thọ rơ-le cơ khí, nhớ quy đổi 1 chu kỳ tương đương 2 lần đóng/ngắt: $N = N_{op}/2$, $T_{min} = t_{year}/N$, $W = T_{min}/(1/a + 1/b)$.
- Với lò nhiệt bậc 1 ($K = R_{th}P$, $\tau = R_{th}C$, $T_\infty = T_a + K$), tính $t_{on} = \tau\ln\dfrac{T_\infty - y_L}{T_\infty - y_H}$, $t_{off} = \tau\ln\dfrac{y_H - T_a}{y_L - T_a}$, $T = t_{on} + t_{off}$ và duty cycle xác lập $D = (r - T_a)/K$. Nếu có thời gian trễ $t_d$, tính vọt lố $\Delta T = \dfrac{T_\infty - y_H}{\tau}t_d$ và biên độ đỉnh–đỉnh $W + 2\Delta T$.
- Với mạch Schmitt trigger đảo đối xứng ($\pm V_{sat}$, $R_1$ nối đất): $k = R_1/(R_1+R_2)$, $V_H = +V_{sat}k$, $V_L = -V_{sat}k$, $\Delta V = 2V_{sat}k$. Khi có $V_{ref}$: $V_H = (V_{ref}R_2 + V_{sat}R_1)/(R_1+R_2)$ và $V_L = (V_{ref}R_2 - V_{sat}R_1)/(R_1+R_2)$.
- Với mạch Schmitt trigger đảo đơn cực (ngõ ra $0$ đến $V_{out}$): không dùng hệ số $2$, tính $k = R_1/(R_1+R_2) = (V_H - V_L)/V_{out}$, $R_2 = R_1/k - R_1$, và $V_{ref} = V_L(R_1+R_2)/R_2$.

### Bài giải mẫu

**Mẫu 12.1.** *(Trung bình)* Một lò nhiệt bậc 1 có nhiệt độ môi trường $T_a = 25^\circ\text{C}$, hằng số thời gian $\tau = 200\text{ s}$ và độ lợi nhiệt $K = R_{th}P = 125^\circ\text{C}$ ($T_\infty = T_a + K = 150^\circ\text{C}$). Bộ điều khiển nhị phân có trễ duy trì nhiệt độ đặt $r = 100^\circ\text{C}$ với nửa dải trễ $\delta = 5^\circ\text{C}$ ($y_L = 95^\circ\text{C}$, $y_H = 105^\circ\text{C}$). Tính thời gian bật $t_{on}$, thời gian tắt $t_{off}$, chu kỳ dao động $T$ và hệ số đóng cắt xác lập $D$.

A. $t_{on} = 36.36\text{ s};\ t_{off} = 25.00\text{ s};\ T = 61.36\text{ s};\ D = 60\%$
B. $t_{on} = 40.13\text{ s};\ t_{off} = 26.71\text{ s};\ T = 66.84\text{ s};\ D = 60\%$
C. $t_{on} = 40.13\text{ s};\ t_{off} = 26.71\text{ s};\ T = 66.84\text{ s};\ D = 80\%$
D. $t_{on} = 26.71\text{ s};\ t_{off} = 40.13\text{ s};\ T = 66.84\text{ s};\ D = 40\%$

> **Lời giải mẫu:** Bước 1: Thời gian gia nhiệt từ $y_L = 95^\circ\text{C}$ lên $y_H = 105^\circ\text{C}$:
>
> $$
> t_{on} = \tau\ln\frac{T_\infty - y_L}{T_\infty - y_H} = 200\ln\frac{150 - 95}{150 - 105} = 200\ln\frac{55}{45} \approx 40.13\text{ s}
> $$
>
> Bước 2: Thời gian làm nguội từ $y_H = 105^\circ\text{C}$ xuống $y_L = 95^\circ\text{C}$:
>
> $$
> t_{off} = \tau\ln\frac{y_H - T_a}{y_L - T_a} = 200\ln\frac{105 - 25}{95 - 25} = 200\ln\frac{80}{70} \approx 26.71\text{ s}
> $$
>
> Bước 3: Chu kỳ dao động giới hạn:
>
> $$
> T = t_{on} + t_{off} = 40.13 + 26.71 = 66.84\text{ s}
> $$
>
> Bước 4: Hệ số đóng cắt xác lập:
>
> $$
> D = \frac{r - T_a}{K} = \frac{100 - 25}{125} = 0.60 = 60\%
> $$
>
> **Đáp án: B**

**Mẫu 12.2.** *(Khó)* Thiết kế mạch ổn nhiệt (thermostat) dùng bộ Schmitt trigger đơn cực kết hợp tầng NPN lái relay: nhiệt độ đặt $r = 60^\circ\text{C}$, dải trễ $W = 4^\circ\text{C}$ ($y_L = 58^\circ\text{C}$, $y_H = 62^\circ\text{C}$), cảm biến nhiệt độ có độ nhạy $k_s = 10\text{ mV}/^\circ\text{C}$, op-amp chạy nguồn đơn $0\text{–}5\text{ V}$, chọn $R_1 = 10\text{ k}\Omega$. Cuộn dây relay cần dòng $I_C = 40\text{ mA}$, được lái bởi transistor NPN có $\beta = 100$ và $V_{BE} = 0.7\text{ V}$. Bộ thông số $(k,\; R_2,\; V_{ref},\; R_B)$ tính theo công thức chuẩn $R_B = (V_{out} - V_{BE}) / (I_C/\beta)$ là:

A. $k = 0.004$, $R_2 = 2.49\text{ M}\Omega$, $V_{ref} = 0.582\text{ V}$, $R_B = 10.75\text{ k}\Omega$
B. $k = 0.008$, $R_2 = 1.24\text{ M}\Omega$, $V_{ref} = 0.585\text{ V}$, $R_B = 1.075\text{ k}\Omega$
C. $k = 0.008$, $R_2 = 1.24\text{ M}\Omega$, $V_{ref} = 0.585\text{ V}$, $R_B = 10.75\text{ k}\Omega$
D. $k = 0.008$, $R_2 = 1.25\text{ M}\Omega$, $V_{ref} = 0.580\text{ V}$, $R_B = 12.50\text{ k}\Omega$

> **Lời giải mẫu:**
>
> Bước 1: Quy đổi ngưỡng nhiệt độ sang điện áp cảm biến ($k_s = 0.010\text{ V}/^\circ\text{C}$):
>
> $$
> V_L = k_s y_L = 0.010 \times 58 = 0.58\text{ V}, \qquad V_H = k_s y_H = 0.010 \times 62 = 0.62\text{ V}.
> $$
>
> Bước 2: Với Schmitt trigger đảo dùng nguồn đơn $0\text{–}V_{out}$ ($V_{out} = 5\text{ V}$), công thức không có hệ số 2:
>
> $$
> k = \frac{R_1}{R_1 + R_2} = \frac{V_H - V_L}{V_{out}} = \frac{0.62 - 0.58}{5} = 0.008.
> $$
>
> Bước 3: Tính $R_2$ và điện áp tham chiếu $V_{ref}$ (với ngõ ra mức thấp $0\text{ V}$):
>
> $$
> R_2 = \frac{R_1}{k} - R_1 = \frac{10}{0.008} - 10 = 1240\text{ k}\Omega = 1.24\text{ M}\Omega,
> $$
>
> $$
> V_{ref} = V_L \frac{R_1 + R_2}{R_2} = 0.58 \times \frac{1250}{1240} \approx 0.585\text{ V}.
> $$
>
> Kiểm tra lại ngưỡng trên: $V_H = \dfrac{V_{ref} R_2 + V_{out} R_1}{R_1 + R_2} = \dfrac{0.58468 \times 1240 + 5 \times 10}{1250} = 0.620\text{ V}$ (khớp chính xác).
>
> Bước 4: Tính điện trở cực B của transistor NPN theo $I_B = I_C / \beta = 0.040 / 100 = 0.0004\text{ A}$:
>
> $$
> R_B = \frac{V_{out} - V_{BE}}{I_C / \beta} = \frac{5 - 0.7}{0.0004} = 10750\,\Omega = 10.75\text{ k}\Omega.
> $$
>
> **Đáp án: C**

### Bài tập tự luyện

**Câu 111.** Thiết kế mạch Schmitt trigger đảo đối xứng dùng op-amp bão hòa ở $\pm V_{sat} = \pm 12\text{ V}$ với điện trở $R_1 = 10\text{ k}\Omega$ nối đất. Để tạo độ rộng dải trễ $\Delta V = 4\text{ V}$ ($V_H = +2\text{ V}$, $V_L = -2\text{ V}$), hệ số phân áp $k$ và giá trị điện trở hồi tiếp dương $R_2$ cần chọn là:

A. $k = 0.167;\ R_2 = 1.67\text{ k}\Omega$
B. $k = 0.333;\ R_2 = 20\text{ k}\Omega$
C. $k = 0.167;\ R_2 = 60\text{ k}\Omega$
D. $k = 0.167;\ R_2 = 50\text{ k}\Omega$

**Câu 112.** Một hệ điều khiển On–Off không có vùng trễ sử dụng cảm biến nhiệt độ có độ nhạy $k_s = 20\text{ mV}/^\circ\text{C}$ với điểm đặt $r = 75^\circ\text{C}$. Khi có nhiễu gần điểm đặt, relay bị đóng/ngắt liên tục (chattering) ở tần số $f_{sw} = 2\text{ Hz}$. Biết tuổi thọ cơ khí của relay là $N_{\max} = 1.0 \times 10^5$ lần đóng/ngắt, hãy tính điện áp ngưỡng $V_{th}$ và tuổi thọ dự kiến $t_{life}$ (giờ).

A. $V_{th} = 1.50\text{ V}$, $t_{life} = 13.89\text{ giờ}$
B. $V_{th} = 0.75\text{ V}$, $t_{life} = 13.89\text{ giờ}$
C. $V_{th} = 1.50\text{ V}$, $t_{life} = 27.78\text{ giờ}$
D. $V_{th} = 1.50\text{ V}$, $t_{life} = 833.33\text{ giờ}$

**Câu 113.** Một hệ điều khiển nhiệt dùng rơ-le cơ khí có tuổi thọ $N_{op} = 1.0\times 10^5$ lần đóng/ngắt và cần vận hành liên tục trong $1$ năm ($t_{year} = 3.15\times 10^7\text{ s}$). Biết nhiệt độ tăng với tốc độ tuyến tính $a = 0.2^\circ\text{C/s}$ khi bật và giảm với tốc độ $b = 0.05^\circ\text{C/s}$ khi tắt. Bề rộng dải trễ tối thiểu $W$ để đảm bảo tuổi thọ rơ-le là:

A. $W = 12.6^\circ\text{C}$
B. $W = 25.2^\circ\text{C}$
C. $W = 50.4^\circ\text{C}$
D. $W = 157.5^\circ\text{C}$

**Câu 114.** Một lò nhiệt bậc 1 có $T_a = 25^\circ\text{C}$, $T_\infty = 145^\circ\text{C}$, hằng số thời gian $\tau = 200\text{ s}$ được điều khiển nhị phân quanh $r = 100^\circ\text{C}$ với bề rộng dải trễ đặt $W = 10^\circ\text{C}$ ($y_L = 95^\circ\text{C}$, $y_H = 105^\circ\text{C}$). Do có thời gian trễ tác động $t_d = 10\text{ s}$, độ vọt lố nhiệt độ $\Delta T$ và biên độ dao động đỉnh–đỉnh thực tế lần lượt bằng:

A. $\Delta T = 2.0^\circ\text{C}$; biên độ đỉnh–đỉnh $= 14.0^\circ\text{C}$
B. $\Delta T = 2.5^\circ\text{C}$; biên độ đỉnh–đỉnh $= 15.0^\circ\text{C}$
C. $\Delta T = 4.0^\circ\text{C}$; biên độ đỉnh–đỉnh $= 18.0^\circ\text{C}$
D. $\Delta T = 2.0^\circ\text{C}$; biên độ đỉnh–đỉnh $= 12.0^\circ\text{C}$

**Câu 115.** Một mạch Schmitt trigger đảo hoạt động với nguồn đơn cực có ngõ ra chuyển đổi giữa $0\text{ V}$ và $V_{out} = 5\text{ V}$, sử dụng điện trở $R_1 = 10\text{ k}\Omega$. Cần thiết kế hai ngưỡng chuyển mạch $V_L = 2.0\text{ V}$ và $V_H = 3.0\text{ V}$. Giá trị $R_2$ và điện áp tham chiếu $V_{ref}$ cần dùng là:

A. $R_2 = 50\text{ k}\Omega;\ V_{ref} = 2.40\text{ V}$
B. $R_2 = 40\text{ k}\Omega;\ V_{ref} = 2.50\text{ V}$
C. $R_2 = 40\text{ k}\Omega;\ V_{ref} = 2.00\text{ V}$
D. $R_2 = 90\text{ k}\Omega;\ V_{ref} = 2.22\text{ V}$

**Câu 116.** Một bộ điều khiển tủ lạnh tác động ngược có vùng trễ giữa $y_L = 3^\circ\text{C}$ và $y_H = 5^\circ\text{C}$: bật máy nén ($u = 1$) khi $y > 5^\circ\text{C}$, tắt máy nén ($u = 0$) khi $y < 3^\circ\text{C}$, giữ nguyên trạng thái khi $3^\circ\text{C} \le y \le 5^\circ\text{C}$. Giả sử trạng thái ban đầu là $u = 0$ và cảm biến ghi được chuỗi nhiệt độ liên tiếp: $4.2,\; 5.3,\; 4.5,\; 3.2,\; 2.8,\; 4.0,\; 5.1^\circ\text{C}$. Chuỗi trạng thái ngõ ra $u$ tương ứng là:

A. `0, 1, 0, 0, 0, 0, 1`
B. `1, 1, 1, 0, 0, 0, 1`
C. `0, 1, 1, 1, 0, 0, 1`
D. `1, 0, 0, 0, 1, 1, 0`

**Câu 117.** Một bồn nước có tiết diện ngang $A = 0.5\text{ m}^2$ được cấp nước bởi máy bơm có lưu lượng riêng $Q_{in} = 0.01\text{ m}^3/\text{s}$ (khi bơm chạy, $u = 1$) và luôn có tải tiêu thụ xả liên tục với lưu lượng $Q_{out} = 0.002\text{ m}^3/\text{s}$ (cả lúc bơm chạy lẫn lúc bơm tắt). Bộ điều khiển bật/tắt có trễ giữ mực nước trong đoạn $[1.2\text{ m},\; 1.6\text{ m}]$. Tính thời gian bơm chạy $t_{on}$, thời gian bơm nghỉ $t_{off}$ và chu kỳ làm việc $T$ của bơm.

A. $t_{on} = 25.0\text{ s}$, $t_{off} = 100.0\text{ s}$, $T = 125.0\text{ s}$
B. $t_{on} = 16.7\text{ s}$, $t_{off} = 100.0\text{ s}$, $T = 116.7\text{ s}$
C. $t_{on} = 100.0\text{ s}$, $t_{off} = 25.0\text{ s}$, $T = 125.0\text{ s}$
D. $t_{on} = 20.0\text{ s}$, $t_{off} = 100.0\text{ s}$, $T = 120.0\text{ s}$

**Câu 118.** Một mạch Schmitt trigger đảo có điện áp bão hòa $\pm V_{sat} = \pm 12\text{ V}$, dùng $R_1 = 10\text{ k}\Omega$, $R_2 = 50\text{ k}\Omega$ và cấp thêm điện áp tham chiếu $V_{ref} = 3\text{ V}$ vào đầu tự do của $R_1$. Hai ngưỡng chuyển mạch $V_H$ và $V_L$ của mạch là:

A. $V_H = 5.00\text{ V};\ V_L = 1.00\text{ V}$
B. $V_H = 4.50\text{ V};\ V_L = 0.50\text{ V}$
C. $V_H = 10.50\text{ V};\ V_L = -9.50\text{ V}$
D. $V_H = 2.00\text{ V};\ V_L = -2.00\text{ V}$

**Câu 119.** Một lò nhiệt được mô hình hóa theo hệ bậc 1 có điện trở nhiệt $R_{th} = 2.0^\circ\text{C/W}$, nhiệt dung $C = 100\text{ J}/^\circ\text{C}$, công suất gia nhiệt $P = 60\text{ W}$ và nhiệt độ môi trường $T_a = 25^\circ\text{C}$. Hãy xác định độ lợi nhiệt $K$, hằng số thời gian $\tau$, nhiệt độ xác lập tối đa $T_\infty$ và thời gian làm nóng ban đầu $t_{\text{warm}}$ từ $T_0 = 25^\circ\text{C}$ lên $T_1 = 105^\circ\text{C}$.

A. $K = 120^\circ\text{C}$, $\tau = 200\text{ s}$, $T_\infty = 145^\circ\text{C}$, $t_{\text{warm}} = 219.72\text{ s}$
B. $K = 120^\circ\text{C}$, $\tau = 200\text{ s}$, $T_\infty = 145^\circ\text{C}$, $t_{\text{warm}} = 95.42\text{ s}$
C. $K = 120^\circ\text{C}$, $\tau = 200\text{ s}$, $T_\infty = 145^\circ\text{C}$, $t_{\text{warm}} = 133.33\text{ s}$
D. $K = 120^\circ\text{C}$, $\tau = 200\text{ s}$, $T_\infty = 120^\circ\text{C}$, $t_{\text{warm}} = 369.17\text{ s}$

**Câu 120.** Mạch robot dò line dùng nguồn $V_{cc} = 5\text{ V}$ có các thông số sau: cảm biến hồng ngoại (IR) trả về $V_{\text{white}} = 3.8\text{ V}$ trên nền trắng và $V_{\text{black}} = 0.6\text{ V}$ trên vạch đen; LED phát hồng ngoại có $V_F = 1.4\text{ V}$, $I_F = 20\text{ mA}$; tầng lái động cơ dùng transistor PNP (cực E nối $V_{cc}$) có $I_C = 200\text{ mA}$, $\beta = 50$, $V_{EB} = 0.7\text{ V}$ và điện áp ngõ ra mức thấp của op-amp là $V_{OP} = 0.3\text{ V}$. Bộ giá trị $(V_{th},\; R_{LED},\; R_B)$ đúng là:

A. $V_{th} = 2.20\text{ V}$, $R_{LED} = 180\,\Omega$, $R_B = 1000\,\Omega$
B. $V_{th} = 2.20\text{ V}$, $R_{LED} = 250\,\Omega$, $R_B = 1000\,\Omega$
C. $V_{th} = 1.60\text{ V}$, $R_{LED} = 180\,\Omega$, $R_B = 1000\,\Omega$
D. $V_{th} = 2.20\text{ V}$, $R_{LED} = 180\,\Omega$, $R_B = 1075\,\Omega$

---

# PHẦN ĐÁP ÁN & LỜI GIẢI CHI TIẾT

## Bảng tra đáp án nhanh (Bài tập tự luyện)

| Dạng | Câu hỏi | Đáp án |
| :--- | :--- | :--- |
| Dạng 1 | Câu 1–10 | **1:** C · **2:** A · **3:** B · **4:** A · **5:** B · **6:** B · **7:** C · **8:** D · **9:** A · **10:** C |
| Dạng 2 | Câu 11–20 | **11:** A · **12:** A · **13:** A · **14:** C · **15:** D · **16:** D · **17:** B · **18:** B · **19:** A · **20:** B |
| Dạng 3 | Câu 21–30 | **21:** C · **22:** A · **23:** B · **24:** B · **25:** C · **26:** C · **27:** D · **28:** B · **29:** A · **30:** D |
| Dạng 4 | Câu 31–40 | **31:** B · **32:** B · **33:** A · **34:** B · **35:** D · **36:** D · **37:** C · **38:** C · **39:** D · **40:** B |
| Dạng 5 | Câu 41–50 | **41:** C · **42:** D · **43:** D · **44:** C · **45:** D · **46:** C · **47:** C · **48:** D · **49:** A · **50:** A |
| Dạng 6 | Câu 51–60 | **51:** D · **52:** D · **53:** B · **54:** C · **55:** C · **56:** C · **57:** D · **58:** D · **59:** C · **60:** B |
| Dạng 7 | Câu 61–70 | **61:** C · **62:** B · **63:** B · **64:** B · **65:** A · **66:** A · **67:** A · **68:** B · **69:** C · **70:** A |
| Dạng 8 | Câu 71–80 | **71:** D · **72:** C · **73:** B · **74:** D · **75:** D · **76:** A · **77:** C · **78:** D · **79:** C · **80:** B |
| Dạng 9 | Câu 81–90 | **81:** B · **82:** C · **83:** D · **84:** A · **85:** A · **86:** A · **87:** D · **88:** D · **89:** C · **90:** A |
| Dạng 10 | Câu 91–100 | **91:** A · **92:** C · **93:** D · **94:** C · **95:** C · **96:** A · **97:** C · **98:** D · **99:** B · **100:** A |
| Dạng 11 | Câu 101–110 | **101:** D · **102:** B · **103:** D · **104:** A · **105:** B · **106:** B · **107:** B · **108:** D · **109:** D · **110:** C |
| Dạng 12 | Câu 111–120 | **111:** D · **112:** A · **113:** B · **114:** A · **115:** B · **116:** C · **117:** A · **118:** B · **119:** A · **120:** A |

## Nguồn đối chiếu cho Bài giải mẫu

- **Mẫu 1.1 — Đáp án: A** *(Độ khó: Khó)* — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 37–44]**
- **Mẫu 1.2 — Đáp án: C** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 2 – Mục 2.7 / Slide 45–46]**
- **Mẫu 2.1 — Đáp án: B** *(Độ khó: Dễ)* — **[Nguồn: Lecture 4 – Mục 1 / Slide 6–7]**
- **Mẫu 2.2 — Đáp án: D** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 4 – Mục 4 / Slide 31]**
- **Mẫu 3.1 — Đáp án: D** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 5 – Mục 6 / Slide 46]**
- **Mẫu 3.2 — Đáp án: D** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 5 – Mục 5 / Slide 32–36]**
- **Mẫu 4.1 — Đáp án: A** *(Độ khó: Dễ)* — **[Nguồn: Lecture 6 – Mục 5 / Slide 32]**
- **Mẫu 4.2 — Đáp án: B** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 6 – Mục 5, 7 / Slide 28, 32, 39]**
- **Mẫu 5.1 — Đáp án: D** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 21]**
- **Mẫu 5.2 — Đáp án: A** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 31]**
- **Mẫu 6.1 — Đáp án: A** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 8 – Mục 8.2 / Slide 10, 16]**
- **Mẫu 6.2 — Đáp án: B** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 8 – Mục 8.4–8.5 / Slide 20–22, 27, 37–38]**
- **Mẫu 7.1 — Đáp án: B** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 34]**
- **Mẫu 7.2 — Đáp án: B** *(Độ khó: Khó)* — **[Nguồn: Lecture 9 – Mục 9.6 / Slide 43]**
- **Mẫu 8.1 — Đáp án: C** *(Độ khó: Khó)* — **[Nguồn: Lecture 10 – Mục 6 / Slide 45]**
- **Mẫu 8.2 — Đáp án: B** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 10 – Mục 3–4 / Slide 13–18, 28]**
- **Mẫu 9.1 — Đáp án: D** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 25]**
- **Mẫu 9.2 — Đáp án: C** *(Độ khó: Khó)* — **[Nguồn: Lecture 11 – Mục 11.5 / Slide 48–50]**
- **Mẫu 10.1 — Đáp án: C** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 12 – Mục 12.4 / Slide 91, 93]**
- **Mẫu 10.2 — Đáp án: C** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 12 – Mục 12.5 / Slide 102, 115]**
- **Mẫu 11.1 — Đáp án: A** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 17, 50]**
- **Mẫu 11.2 — Đáp án: B** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 13 – Mục 13.4 / Slide 60, 68]**
- **Mẫu 12.1 — Đáp án: B** *(Độ khó: Trung bình)* — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 40, 43]**
- **Mẫu 12.2 — Đáp án: C** *(Độ khó: Khó)* — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 45–50]**

## Lời giải chi tiết bài tập tự luyện

- **Câu 1 (Dạng 1) — Đáp án: C** *(Độ khó: Dễ)* — Bước 1: Rút gọn vòng trong hồi tiếp âm đơn vị: $T_1(s) = \dfrac{G_1}{1 + G_1 H_1} = \dfrac{6/(s+2)}{1 + 6/(s+2)} = \dfrac{6}{s+8}$. Bước 2: Nhân nối tiếp với $G_2(s)$: $G_{eq}(s) = T_1(s)G_2(s) = \dfrac{12}{(s+8)(s+3)} = \dfrac{12}{s^2 + 11s + 24}$. Bước 3: Đóng vòng hồi tiếp âm ngoài với $H_2 = 0.5$: $T(s) = \dfrac{12}{s^2 + 11s + 24 + 0.5 \times 12} = \dfrac{12}{s^2 + 11s + 30}$. — **[Nguồn: Lecture 2 – Mục 2.5 / Slide 30]**
- **Câu 2 (Dạng 1) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Tính nhánh song song $G_1(s) - G_2(s) = \dfrac{2}{s+1} - \dfrac{1}{s+3} = \dfrac{2(s+3) - (s+1)}{(s+1)(s+3)} = \dfrac{s+5}{(s+1)(s+3)}$. Bước 2: Nhân nối tiếp với $G_3(s) = \dfrac{s+3}{s+2}$ và triệt tiêu thừa số chung $(s+3)$ thu được $G_{\text{td}}(s) = \dfrac{s+5}{(s+1)(s+2)}$. (Các giá trị nhiễu thường phát sinh do cộng thay vì trừ, rút gọn nhầm mẫu số hoặc bỏ sót thừa số $(s+1)$.) — **[Nguồn: Lecture 2 – Mục 2.5 / Slide 28–29]**
- **Câu 3 (Dạng 1) — Đáp án: B** *(Độ khó: Trung bình)* — Bước 1: Khi dời $G(s)$ xuôi chiều qua điểm cộng, ngõ ra mới có dạng $Y(s) = G(s)\big(R(s) - M(s)X(s)\big) = G(s)R(s) - G(s)M(s)X(s)$. Bước 2: Để bảo toàn $Y(s) = G(s)R(s) - X(s)$, ta cần $G(s)M(s) = 1 \Rightarrow M(s) = \dfrac{1}{G(s)} = \dfrac{s+5}{s+2}$. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 32]**
- **Câu 4 (Dạng 1) — Đáp án: A** *(Độ khó: Trung bình)* — Bước 1: Ban đầu, nhánh phụ nhận $Z(s) = Y(s) = G(s)U(s)$. Bước 2: Khi dời $G(s)$ xuôi chiều qua điểm rẽ nhánh, điểm rẽ nhánh lúc này lấy trực tiếp $U(s)$. Do đó cần nhân bản khối $G(s) = \dfrac{4}{s+1}$ đặt trên nhánh phụ để giữ $Z(s) = G(s)U(s)$. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 34]**
- **Câu 5 (Dạng 1) — Đáp án: B** *(Độ khó: Trung bình)* — Bước 1: Hàm truyền ban đầu là $\dfrac{Y(s)}{R(s)} = \dfrac{G}{1+GH} = \dfrac{1}{H}\cdot\dfrac{GH}{1+GH}$. Bước 2: Khối đặt trước điểm cộng là $F(s) = \dfrac{1}{H(s)} = \dfrac{2}{s+1}$. Bước 3: Nhánh tiến trong vòng hồi tiếp âm đơn vị là $G_{eq}(s) = G(s)H(s) = \dfrac{4}{s+3}\cdot\dfrac{s+1}{2} = \dfrac{2(s+1)}{s+3}$. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 36]**
- **Câu 6 (Dạng 1) — Đáp án: B** *(Độ khó: Trung bình)* — Bước 1: Do phép tổng ngầm tại nút của SFG luôn là phép cộng $(+)$, phương trình $E = R - H(s)Y = R + (-0.2)Y$ cho trọng số nhánh hồi tiếp $w_{YE} = -0.2$. Bước 2: Hàm truyền vòng kín hồi tiếp âm là $\dfrac{Y(s)}{R(s)} = \dfrac{G}{1+GH} = \dfrac{10/(s+5)}{1 + 2/(s+5)} = \dfrac{10}{s+7}$. — **[Nguồn: Lecture 2 – Mục 2.7 / Slide 45]**
- **Câu 7 (Dạng 1) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Biểu thức ban đầu là $Y(s) = [U_1(s) - X(s)]G(s) = U_1(s)G(s) - X(s)G(s)$. Bước 2: Khi dời $G(s)$ lùi sang trước điểm cộng trên nhánh $U_1(s)$ và giữ nguyên dấu $-$ ở nhánh phụ, để bảo toàn số hạng $-X(s)G(s)$ thì nhánh phụ $X(s)$ phải chèn đúng khối $G(s) = \dfrac{s+4}{s+2}$. Lỗi nhầm thành $1/G(s)$ xuất hiện khi lẫn với quy tắc dời qua điểm rẽ nhánh; lỗi thêm dấu $-$ làm đổi thành $+X(s)G(s)$. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 33]**
- **Câu 8 (Dạng 1) — Đáp án: D** *(Độ khó: Khó)* — Bước 1: Rút gọn vòng trong hồi tiếp dương quanh $G_2$: $T_{in}(s) = \dfrac{G_2}{1 - G_2 H_2} = \dfrac{5/(s+4)}{1 - 1/(s+4)} = \dfrac{5}{s+3}$. Bước 2: Mắc nối tiếp với $G_1(s)$: $G_1(s)T_{in}(s) = \dfrac{10}{(s+1)(s+3)} = \dfrac{10}{s^2 + 4s + 3}$. Bước 3: Đóng vòng ngoài hồi tiếp âm đơn vị ($H_1 = 1$): $\dfrac{Y(s)}{R(s)} = \dfrac{10}{s^2 + 4s + 3 + 10} = \dfrac{10}{s^2 + 4s + 13}$. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 39]**
- **Câu 9 (Dạng 1) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Gọi tín hiệu gốc trước điểm rẽ nhánh là $U(s)$. Sau khi dời $G(s) = \dfrac{5}{s+4}$ lùi qua điểm rẽ nhánh, tín hiệu đi ra cả hai nhánh đều là $U(s)G(s)$. Bước 2: Để giữ nguyên tín hiệu ban đầu $U(s)$ cấp cho khối $G_4(s)$ trên nhánh rẽ phụ, ta phải chèn khối nghịch đảo $\dfrac{1}{G(s)} = \dfrac{s+4}{5}$. Bước 3: Rút gọn nối tiếp trên nhánh rẽ phụ: $\dfrac{s+4}{5} \cdot \dfrac{10}{s+4} = 2$ (hằng số). Nhiễu $\dfrac{50}{(s+4)^2}$ xảy ra do chèn nhầm $G(s)$ thay vì $1/G(s)$; nhiễu hằng số $1$ do chèn sai hệ số $\dfrac{s+4}{10}$. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 35, 39–40]**
- **Câu 10 (Dạng 1) — Đáp án: C** *(Độ khó: Khó)* — Bước 1: Thay $V = G_1 E$ và $Y = G_2 V = G_1 G_2 E$ vào phương trình điểm cộng: $E = R - H_1 G_1 E - H_2 G_1 G_2 E \Rightarrow E(1 + G_1 H_1 + G_1 G_2 H_2) = R$. (Tương đương khi dời điểm rẽ nhánh $V$ qua $G_2$ rồi gom hai vòng hồi tiếp.) Bước 2: Thay số $G_1 = \dfrac{1}{s+1}$, $G_2 = \dfrac{4}{s+2}$, $H_1 = 1$, $H_2 = 0.5$: $\dfrac{Y}{R} = \dfrac{4/[(s+1)(s+2)]}{1 + 1/(s+1) + 2/[(s+1)(s+2)]} = \dfrac{4}{(s+1)(s+2) + (s+2) + 2} = \dfrac{4}{s^2 + 4s + 6}$. Kiểm chứng: tại $s = 0$ cho $\dfrac{4}{6} \approx 0.667$; tại $s = 1$ cho $\dfrac{4}{11} \approx 0.364$. (Các biểu thức $s^2+4s+4$, $s^2+2s+2$, $s^2+4s+8$ sai do sót hệ số, nhầm dấu vòng $H_1$ hoặc đếm thừa vòng $H_2$.) — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 37–44]**
- **Câu 11 (Dạng 2) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Ta có $25.28 / 40 = 0.632 \approx 1 - e^{-1}$, do đó mốc $t = 12\text{ s}$ chính là $1\tau \Rightarrow \tau = 12\text{ s}$. Bước 2: Tại $t = 24\text{ s} = 2\tau$: $y(24) = 40(1 - e^{-2}) = 40 \times 0.8647 \approx 34.59^\circ\text{C}$. — **[Nguồn: Lecture 4 – Mục 1 / Slide 6–7]**
- **Câu 12 (Dạng 2) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Chia hai vế phương trình $J\dot{\omega} + b\omega = T_m$ cho $b$ để đưa về dạng chuẩn $\tau\dot{\omega} + \omega = K T_m$: $\dfrac{J}{b}\dot{\omega} + \omega = \dfrac{1}{b} T_m$. Bước 2: Tính $K = \dfrac{1}{b} = \dfrac{1}{0.8} = 1.25\text{ rad/(N}\cdot\text{m}\cdot\text{s)}$ và $\tau = \dfrac{J}{b} = \dfrac{0.4}{0.8} = 0.5\text{ s}$. Bước 3: Tại $T_m = 4\text{ N}\cdot\text{m}$ và $\omega = 2\text{ rad/s}$, tốc độ biến thiên là $\dot{\omega} = \dfrac{T_m - b\omega}{J} = \dfrac{4 - 0.8 \times 2}{0.4} = \dfrac{2.4}{0.4} = 6.0\text{ rad/s}^2$. (Các bẫy gồm đảo $b$ với $1/b$, lấy $b/J = 2$ thay vì $J/b$, và cộng nhầm $+b\omega$ ra $14.0\text{ rad/s}^2$.) — **[Nguồn: Lecture 4 – Mục 2 / Slide 10–12]**
- **Câu 13 (Dạng 2) — Đáp án: A** *(Độ khó: Trung bình)* — Bước 1: So khớp phương trình chuẩn $\ddot{y} + 2\zeta\omega_n\dot{y} + \omega_n^2 y = K\omega_n^2 u$: $\omega_n = \sqrt{25} = 5\text{ rad/s}$, $2\zeta\omega_n = 6 \Rightarrow \zeta = 0.6$. Bước 2: $t_r(10\text{–}90\%) \approx \dfrac{0.8 + 2.5\zeta}{\omega_n} = \dfrac{0.8 + 1.5}{5} = 0.46\text{ s}$. Bước 3: $t_r(0\text{–}100\%) \approx \dfrac{1.8}{\omega_n} = \dfrac{1.8}{5} = 0.36\text{ s}$ *(theo quy ước xấp xỉ trên slide; thực tế giải tích có $t_r(10\text{–}90\%) < t_r(0\text{–}100\%)$)*. — **[Nguồn: Lecture 4 – Mục 4 / Slide 25]**
- **Câu 14 (Dạng 2) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Trích xuất thông số: $\omega_n = \sqrt{16} = 4\text{ rad/s}$, $2\zeta\omega_n = 4 \Rightarrow \zeta = 0.5$, độ lợi DC $K = 32/16 = 2.0 \Rightarrow y_{ss} = 2.0$. Bước 2: $POT = e^{-\frac{0.5\pi}{\sqrt{1-0.25}}}\times 100\% = e^{-\pi/\sqrt{3}}\times 100\% \approx 16.3\%$. Bước 3: $y_{peak} = y_{ss}(1 + POT/100) = 2.0 \times 1.1630 \approx 2.33$; $t_p = \dfrac{\pi}{4\sqrt{0.75}} \approx 0.91\text{ s}$. — **[Nguồn: Lecture 4 – Mục 4 / Slide 26–27]**
- **Câu 15 (Dạng 2) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Từ $s^2 + 2\zeta\omega_n s + \omega_n^2 = s^2 + 8s + 100$, suy ra $2\zeta\omega_n = 8 \Rightarrow \zeta\omega_n = 4\text{ s}^{-1}$. Bước 2: Tiêu chuẩn $\pm 2\%$: $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n} = \dfrac{4}{4} = 1.00\text{ s}$. Bước 3: Tiêu chuẩn $\pm 5\%$: $t_s(5\%) \approx \dfrac{3}{\zeta\omega_n} = \dfrac{3}{4} = 0.75\text{ s}$. — **[Nguồn: Lecture 4 – Mục 4 / Slide 28–29]**
- **Câu 16 (Dạng 2) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Ta có $\dfrac{\Delta t}{\tau} = \dfrac{0.3}{1.5} = 0.2$ và $Ku = 2.0$. Bước 2: Tại $k = 0$: $y(1) = 0 + 0.2(2.0 - 0) = 0.40$. Bước 3: Tại $k = 1$: $y(2) = 0.40 + 0.2(2.0 - 0.40) = 0.40 + 0.32 = 0.72$. — **[Nguồn: Lecture 4 – Mục 5 / Slide 33]**
- **Câu 17 (Dạng 2) — Đáp án: B** *(Độ khó: Trung bình)* — Bước 1: Tần số riêng $\omega_n = \sqrt{\dfrac{k}{m}} = \sqrt{\dfrac{50}{2}} = 5\text{ rad/s}$. Bước 2: Hệ số cản tới hạn $c_{cr} = 2\sqrt{km} = 2\sqrt{50 \times 2} = 20\text{ N}\cdot\text{s/m}$. Bước 3: Hệ số tắt dần $\zeta = \dfrac{c}{c_{cr}} = \dfrac{8}{20} = 0.4$. Vì $0 < \zeta < 1$ nên hệ dao động dưới tới hạn (underdamped). (Các nhiễu do quên hệ số $2$ trong mẫu số $\zeta$, đảo $\sqrt{m/k} = 0.2$, hoặc nhân thừa $2$ vào $c_{cr} = 40$.) — **[Nguồn: Lecture 4 – Mục 2 / Slide 13–15]**
- **Câu 18 (Dạng 2) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Kiểm tra $POT$ với $\zeta = 0.5$: $e^{-\frac{0.5\pi}{\sqrt{0.75}}}\times 100\% = e^{-\pi/\sqrt{3}}\times 100\% \approx 16.30\%$. Bước 2: Từ $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n} = 2.0\text{ s} \Rightarrow \omega_n = \dfrac{4}{0.5 \times 2.0} = 4.0\text{ rad/s}$. — **[Nguồn: Lecture 4 – Mục 4 / Slide 27–28]**
- **Câu 19 (Dạng 2) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Tính độ vọt lố tương đối $OS = \dfrac{y_{\text{peak}} - y_{ss}}{y_{ss}} = \dfrac{2.508 - 2.0}{2.0} = 0.254$ ($25.4\%$). Bước 2: Suy ra $\zeta = \dfrac{-\ln(OS)}{\sqrt{\pi^2 + [\ln(OS)]^2}} \approx \dfrac{1.3704}{\sqrt{9.8696 + 1.8781}} \approx 0.40$. Bước 3: Từ $t_p = \dfrac{\pi}{\omega_n \sqrt{1 - \zeta^2}}$ tính $\omega_n = \dfrac{\pi}{0.686 \sqrt{1 - 0.40^2}} \approx 5.0\text{ rad/s}$. Bước 4: Tính $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n} = \dfrac{4}{0.40 \times 5.0} = 2.0\text{ s}$ và $t_r(10\text{–}90\%) \approx \dfrac{0.8 + 2.5\zeta}{\omega_n} = \dfrac{0.8 + 1.0}{5.0} = 0.36\text{ s}$. (Các bẫy gồm quên chia $\omega_n$ ra $t_r = 1.80\text{ s}$, lấy nhầm $OS = 0.254$ làm $\zeta$ và bỏ $\sqrt{1-\zeta^2}$ ra $4.58$, hoặc tính sai $t_s = 1.25\text{ s}$.) — **[Nguồn: Lecture 4 – Mục 4 / Slide 25–28]**
- **Câu 20 (Dạng 2) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Với ngõ vào nấc $r = 2$, giá trị xác lập của ngõ ra là $y_{ss} = K r = 1.5 \times 2 = 3.0$. Bước 2: Sai số xác lập $e_{ss} = r_{ss} - y_{ss} = 2.0 - 3.0 = -1.0$ (chú ý dấu âm vì ngõ ra vượt giá trị đặt). Bước 3: Khoảng dung sai $\pm 2\%$ quanh $y_{ss}$ là $[0.98 y_{ss};\, 1.02 y_{ss}] = [2.94;\, 3.06]$. Bước 4: Thời gian xác lập tiêu chuẩn $2\%$ là $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n} = \dfrac{4}{0.6 \times 4} = \dfrac{5}{3} \approx 1.67\text{ s}$. (Các bẫy gồm lấy $2\%$ quanh $r = 2$ thành $[1.96;\, 2.04]$, nhầm dấu sai số thành $+1.0$, hoặc dùng hệ số $3$ thay vì $4$ cho ra $t_s = 1.25\text{ s}$.) — **[Nguồn: Lecture 4 – Mục 3–4 / Slide 22–23, 28–30]**
- **Câu 21 (Dạng 3) — Đáp án: C** *(Độ khó: Dễ)* — Bước 1: Ở trạng thái xác lập, $y_{ss} = \dfrac{K_p}{1 + K_p} \Rightarrow e_{ss} = 1 - y_{ss} = \dfrac{1}{1 + K_p}$. Bước 2: Với $K_p = 3$: $e_{ss} = \dfrac{1}{1+3} = 0.25$. Bước 3: Với $K_p = 9$: $e_{ss} = \dfrac{1}{1+9} = 0.10$. — **[Nguồn: Lecture 5 – Mục 3 / Slide 20]**
- **Câu 22 (Dạng 3) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Bộ P: $K_p = 0.5 K_u = 0.5 \times 12 = 6.0$. Bước 2: Bộ PI: $K_p = 0.45 K_u = 0.45 \times 12 = 5.4$ và $T_i = \dfrac{P_u}{1.2} = \dfrac{2.4}{1.2} = 2.0\text{ s}$. — **[Nguồn: Lecture 5 – Mục 5 / Slide 35]**
- **Câu 23 (Dạng 3) — Đáp án: B** *(Độ khó: Trung bình)* — Bước 1: Tính tích $RL = 0.20 \times 2.0 = 0.40$. Bước 2: Với bộ PID theo Ziegler–Nichols vòng hở: - $K_p = \dfrac{1.2}{RL} = \dfrac{1.2}{0.40} = 3.0$. - $T_i = 2L = 4.0\text{ s}$. - $T_d = 0.5L = 1.0\text{ s}$. — **[Nguồn: Lecture 5 – Mục 5 / Slide 33]**
- **Câu 24 (Dạng 3) — Đáp án: B** *(Độ khó: Trung bình)* — Bước 1: Tính tích $RL = 0.25 \times 1.2 = 0.30$. Bước 2: Với bộ PI theo Ziegler–Nichols vòng hở: - $K_p = \dfrac{0.9}{RL} = \dfrac{0.9}{0.30} = 3.0$. - $T_i = \dfrac{L}{0.3} = \dfrac{1.2}{0.3} = 4.0\text{ s}$. — **[Nguồn: Lecture 5 – Mục 5 / Slide 33]**
- **Câu 25 (Dạng 3) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Với bộ PID theo Ziegler–Nichols vòng kín: - $K_p = 0.6 K_u = 0.6 \times 10 = 6.0$. - $T_i = \dfrac{P_u}{2} = \dfrac{4.0}{2} = 2.0\text{ s}$. - $T_d = \dfrac{P_u}{8} = \dfrac{4.0}{8} = 0.5\text{ s}$. — **[Nguồn: Lecture 5 – Mục 5 / Slide 35]**
- **Câu 26 (Dạng 3) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Ở trạng thái xác lập ($\dot{y} = 0$), phương trình đối tượng cho $y_{ss} = u_{ss} = K_p(r - y_{ss}) \Rightarrow y_{ss} = \dfrac{K_p}{1 + K_p} r$. (Hằng số thời gian $\tau = 3\text{ s}$ không ảnh hưởng đến $e_{ss}$.) Bước 2: Sai số xác lập tương đối với $r = 1$ là $e_{ss} = r - y_{ss} = \dfrac{1}{1 + K_p}$. Khi $K_p = 4$, ta có $e_{ss} = \dfrac{1}{1 + 4} = 0.20 = 20\%$. Bước 3: Để $e_{ss} \le 0.05$ thì $\dfrac{1}{1 + K_p} \le 0.05 \Rightarrow 1 + K_p \ge 20 \Rightarrow K_p \ge 19$, vậy $K_{p,\min} = 19$. (Các bẫy gồm lấy $1/K_p = 25\%$, quên trừ $1$ ra $K_{p,\min} = 20$, hoặc nhân nhầm với $\tau = 3$ ra $57$.) — **[Nguồn: Lecture 5 – Mục 8 / Slide 20, 52]**
- **Câu 27 (Dạng 3) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Độ dốc tiếp tuyến tại điểm uốn là $R = \dfrac{\Delta y}{T} = \dfrac{2.0}{4.0} = 0.5\text{ s}^{-1}$, suy ra tích $RL = 0.5 \times 0.8 = 0.4$. Bước 2: Theo bảng Ziegler–Nichols vòng hở, bộ **P** có $K_{p,\text{P}} = \dfrac{1}{RL} = \dfrac{1}{0.4} = 2.50$ và bộ **PID** có $K_{p,\text{PID}} = \dfrac{1.2}{RL} = \dfrac{1.2}{0.4} = 3.00$. (Các bẫy gồm lấy nghịch đảo $R = T/\Delta y = 2.0$, quên nhân $R$ chỉ chia cho $L$, hoặc đảo ngược $K_p$ giữa P và PID.) — **[Nguồn: Lecture 5 – Mục 5 / Slide 32–33]**
- **Câu 28 (Dạng 3) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Tính từng số hạng gia số: - $\Delta u_P = 3.0(-0.1 - 0.2) = -0.90$. - $\Delta u_I = 25.0 \times 0.02 \times (-0.1) = -0.05$. - $\Delta u_D = \dfrac{0.04}{0.02}\big(-0.1 - 2\times 0.2 + 0.8\big) = 2.0 \times 0.3 = +0.60$. Bước 2: Cộng vào $u(k-1)$: $u(k) = 10.00 - 0.90 - 0.05 + 0.60 = 9.65$. — **[Nguồn: Lecture 5 – Mục 6 / Slide 44]**
- **Câu 29 (Dạng 3) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Sai số hiện tại $e(k) = r - y(k) = 1 - 0.30 = 0.70$. Bước 2: Cập nhật tích phân `integ` $= 0.50 + 0.70 \times 0.1 = 0.57$. Bước 3: Tính thành phần đạo hàm trên tín hiệu đo: $-K_d \dfrac{y(k) - y_{\text{prev}}}{dt} = -0.2 \times \dfrac{0.30 - 0.20}{0.1} = -0.20$. Bước 4: Lệnh điều khiển $u(k) = 4(0.70) + 2(0.57) - 0.20 = 2.80 + 1.14 - 0.20 = 3.74$. Bước 5: Cập nhật đối tượng theo Euler: $y(k+1) = 0.30 + 0.1 \times \dfrac{3.74 - 0.30}{2} = 0.30 + 0.172 = 0.472$. (Các bẫy gồm quên khâu đạo hàm ra $u = 3.94$, đảo dấu đạo hàm ra $u = 4.14$, hoặc quên nhân $dt$ trong tích phân ra $\text{integ} = 1.20$ và $u = 5.00$.) — **[Nguồn: Lecture 5 – Mục 6–7 / Slide 41, 49–50]**
- **Câu 30 (Dạng 3) — Đáp án: D** *(Độ khó: Khó)* — Bước 1: Áp dụng luật PID gia số $\Delta u(k) = K_p [e(k) - e(k-1)] + K_i T e(k) + \dfrac{K_d}{T}[e(k) - 2e(k-1) + e(k-2)]$. Bước 2: Tính từng số hạng: khâu P $= 2(0.8 - 0.4) = 0.80$; khâu I $= 10 \times 0.05 \times 0.8 = 0.40$; khâu D $= \dfrac{0.05}{0.05}(0.8 - 2 \times 0.4 + 0.2) = 0.20$. Cộng lại được $\Delta u = 0.80 + 0.40 + 0.20 = 1.40$. Bước 3: Áp dụng giới hạn tốc độ $|\Delta u| \le 0.50$ cho $\Delta u_{\text{clamp}} = 0.50$, suy ra $u(k) = u(k-1) + \Delta u_{\text{clamp}} = 3.00 + 0.50 = 3.50$. PID gia số rất thuận lợi cho rate limiting vì chỉ cần kẹp trực tiếp gia số $\Delta u$ trước khi cộng vào $u(k-1)$ và không phải duy trì tổng tích phân dài hạn. (Các nhiễu gồm quên kẹp ra $u = 4.40$, sót số hạng $K_p$ ra $\Delta u = 0.60$, hoặc quên nhân $T$ ở khâu tích phân ra $\Delta u = 9.00$.) — **[Nguồn: Lecture 5 – Mục 6 / Slide 44–45]**
- **Câu 31 (Dạng 4) — Đáp án: B** *(Độ khó: Dễ)* — Tổng chu kỳ lặp của đèn giao thông là: $T_{\text{cycle}} = T_{\text{red}} + T_{\text{green}} + T_{\text{yellow}} = 20 + 15 + 5 = 40\text{ s}$. Chia lấy dư thời điểm $t = 112\text{ s}$ cho chu kỳ $40\text{ s}$: $112 = 2 \times 40 + 32 \implies t_{\text{mod}} = 32\text{ s}$. Phân khoảng trong một chu kỳ: - $[0,\, 20)\text{ s}$: đèn `RED` - $[20,\, 35)\text{ s}$: đèn `GREEN` - $[35,\, 40)\text{ s}$: đèn `YELLOW` Vì $20 \le 32 < 35$, tại $t = 112\text{ s}$ đèn `GREEN` đang sáng. — **[Nguồn: Lecture 6 – Mục 3 / Slide 20]**
- **Câu 32 (Dạng 4) — Đáp án: B** *(Độ khó: Dễ)* — Điều kiện rời khỏi bước `S0` sang `S1` là `T1 = Start AND (Level = LOW)`. Khi `Start = 1` và `Level = HIGH`, ta có `(Level = LOW) = 0`, nên: `T1 = 1 AND 0 = 0`. Vì không có chuyển tiếp hợp lệ rời khỏi `S0`, hệ tiếp tục giữ nguyên trạng thái nghỉ tại `S0`, cả hai van đều tắt: `(Y_inlet, Y_outlet) = (0, 0)`. — **[Nguồn: Lecture 6 – Mục 4 / Slide 25]**
- **Câu 33 (Dạng 4) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Đèn khởi đầu ở `OFF`, sau mỗi lần nhấn đảo trạng thái (`OFF -> ON -> OFF -> ...`) nên lịch sử 7 lần nhấn là `[ON, OFF, ON, OFF, ON, OFF, ON]`, tức sau 7 lần (số lẻ) đèn `ON`. Bước 2: Logic tổ hợp thuần chỉ phụ thuộc đầu vào hiện tại và không có bộ nhớ; trong khi cùng một sự kiện nhấn nút phải tạo ra hai ngõ ra khác nhau tùy trạng thái trước đó nên bắt buộc dùng logic tuần tự có nhớ. (Nhầm số lẻ thành `OFF` hoặc gán lỗi cho bộ định thời đều sai bản chất.) — **[Nguồn: Lecture 6 – Mục 3, 7 / Slide 16–19, 38]**
- **Câu 34 (Dạng 4) — Đáp án: B** *(Độ khó: Trung bình)* — Hai nhánh thực hiện đồng thời (song song) tương ứng với cấu trúc rẽ nhánh và hội tụ `AND`. Trong biểu đồ SFC, rẽ nhánh và hội tụ `AND` được ký hiệu bằng **hai vạch ngang đôi**. Tại điểm hội tụ `AND`, bước kế tiếp `S4` chỉ kích hoạt khi đồng thời cả hai bước trước và điều kiện chuyển tiếp đều đúng: `S4 = S2 AND S3 AND T2`. — **[Nguồn: Lecture 6 – Mục 5 / Slide 30]**
- **Câu 35 (Dạng 4) — Đáp án: D** *(Độ khó: Trung bình)* — Do sử dụng tiếp điểm thường đóng (`NC`) mắc nối tiếp chéo, phương trình logic mạch khóa liên động phần cứng là: $K_1 = \mathrm{FWD} \cdot \overline{K_2}, \qquad K_2 = \mathrm{REV} \cdot \overline{K_1}$. Khi `K1 = 1`, tiếp điểm `NC K1` ở nhánh 2 mở ra ($\overline{K_1} = 0$). Do đó dù `REV = 1`, ta vẫn có $K_2 = 1 \cdot 0 = 0$. Vì `K2 = 0` nên `NC K2` vẫn đóng ($\overline{K_2} = 1$), giữ $K_1 = 1 \cdot 1 = 1$. Kết quả là `(K1, K2) = (1, 0)`. — **[Nguồn: Lecture 6 – Mục 6 / Slide 34]**
- **Câu 36 (Dạng 4) — Đáp án: D** *(Độ khó: Trung bình)* — Tính điều kiện chuyển tiếp `T2`: `T2 = (Metal OR Heavy) AND NOT(E_stop) = (0 OR 1) AND (NOT 1) = 1 AND 0 = 0`. Theo logic bước đơn giản hóa: - `Step 2 = Step 1 AND T2 = 1 AND 0 = 0` - `Action 2 = Step 2 = 0` Về mặt an toàn hệ thống, `E_stop` chỉ là tín hiệu điều khiển gửi về bộ điều khiển, không thay thế thiết bị cắt nguồn vật lý nên vẫn bắt buộc phải có cầu dao ngắt nguồn chính. — **[Nguồn: Lecture 6 – Mục 6 / Slide 36]**
- **Câu 37 (Dạng 4) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Rẽ nhánh và hội tụ chọn lựa `OR` (chỉ chạy đúng một trong hai nhánh) trên biểu đồ SFC được ký hiệu bằng **1 vạch ngang đơn** (còn 2 vạch ngang đôi là nhánh song song `AND`). Bước 2: Bước `S4` được kích hoạt khi nhánh trái hoàn tất (`S2 AND Done_left`) **hoặc** nhánh phải hoàn tất (`S3 AND Done_right`), nên phương trình đúng là `S4 = (S2 AND Done_left) OR (S3 AND Done_right)`. (Dùng phép `AND` giữa hai nhánh sẽ gây khóa chết vì hai nhánh không chạy đồng thời.) — **[Nguồn: Lecture 6 – Mục 5 / Slide 29]**
- **Câu 38 (Dạng 4) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Thời gian bơm đầy lý thuyết $T_{\text{theo}} = \dfrac{600}{20} = 30\text{ phút} = 1800\text{ s}$. Bước 2: Cộng dự phòng $20\%$ thu được $T_{\text{timeout}} = 1.20 \times 30 = 36\text{ phút} = 2160\text{ s}$. Bước 3: Nếu quá ngưỡng `Timeout` mà `Level_High` vẫn bằng `0` (có thể hỏng cảm biến, kẹt van hoặc mất lưu lượng), hệ thống phải phát cảnh báo lỗi và dừng bơm an toàn, tuyệt đối không tự ép chuyển bước. (Quên cộng $20\%$ ra $30\text{ phút}$ hoặc trừ nhầm ra $24\text{ phút}$ đều sai.) — **[Nguồn: Lecture 6 – Mục 1, 6 / Slide 6, 36]**
- **Câu 39 (Dạng 4) — Đáp án: D** *(Độ khó: Khó)* — Bước 1: Khi `Open_in = 0, Open_out = 1` và trạng thái cũ đang là `V_in = 1, V_out = 0`, câu lệnh `IF Open_in AND NOT V_out THEN V_in = 1` cho kết quả sai nhưng vì thiếu `ELSE` nên `V_in` không bị gán về `0` mà vẫn bị giữ nguyên `1` (kẹt chốt). Bước 2: Câu lệnh kế tiếp xét `Open_out AND NOT V_in = 1 AND 0 = 0` nên `V_out` không thể mở và kẹt mãi ở `0`. Bước 3: Để an toàn tuyệt đối (fail-safe), phải thêm nhánh `ELSE V_in = 0;` (và `ELSE V_out = 0;`) trong phần mềm đồng thời bổ sung tiếp điểm thường đóng (NC) khóa chéo phần cứng như lớp bảo vệ độc lập. — **[Nguồn: Lecture 6 – Mục 6–7 / Slide 35, 40]**
- **Câu 40 (Dạng 4) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Chu kỳ đèn giao thông là $T = 25 + 20 + 5 = 50\text{ s}$ (pha `RED` chu kỳ 1 từ $0$ đến $25\text{ s}$, pha `RED` chu kỳ 2 từ $50$ đến $75\text{ s}$). Bước 2: Nút nhấn ở $t = 10\text{ s}$ xảy ra giữa pha `RED` chu kỳ 1 nên cờ `Ped_req` được lưu và chỉ kích hoạt nhánh song song `AND` ngay đầu pha `RED` chu kỳ 2 tại $t = 50\text{ s}$. Bước 3: Nhánh người đi bộ chạy `Walk` ($15\text{ s}$, từ $50\text{ s}$ đến $65\text{ s}$) rồi `Flash` ($5\text{ s}$, kết thúc tại $t = 70\text{ s}$). Bước 4: Theo quy tắc hội tụ `AND` (2 vạch ngang đôi), **cả hai nhánh** đều phải hoàn tất thì mới được thoát bước (nhánh xe xong lúc $75\text{ s}$, nhánh người đi bộ xong lúc $70\text{ s}$ nên chuyển bước chung tại $75\text{ s}$). — **[Nguồn: Lecture 6 – Mục 5, 7 / Slide 30–31, 41]**
- **Câu 41 (Dạng 5) — Đáp án: C** *(Độ khó: Dễ)* — Áp dụng tính chất tuyến tính $\mathcal{L}\{af + bg\} = aF + bG$ và bảng biến đổi cơ bản: - $\mathcal{L}\{3u(t)\} = \dfrac{3}{s}$ - $\mathcal{L}\{-5e^{-2t}\} = -\dfrac{5}{s + 2}$ - $\mathcal{L}\{4\sin(3t)\} = 4 \cdot \dfrac{3}{s^2 + 3^2} = \dfrac{12}{s^2 + 9}$. Cộng ba thành phần ta được: $F(s) = \dfrac{3}{s} - \dfrac{5}{s + 2} + \dfrac{12}{s^2 + 9}$ — **[Nguồn: Lecture 7 – Mục 7.2 / Slide 14]**
- **Câu 42 (Dạng 5) — Đáp án: D** *(Độ khó: Dễ)* — Bước 1: Tính $sF(s) = \dfrac{3s^2 + 8s + 12}{(s+2)(s+3)}$. Vì $F(s)$ hợp thức chặt (strictly proper, bậc tử $2 <$ bậc mẫu $3$) nên IVT cho $f(0^+) = \lim_{s\to\infty} sF(s) = \dfrac{3}{1} = 3$. Bước 2: Các cực của $sF(s)$ là $s = -2$ và $s = -3$ đều nằm nghiêm ngặt bên trái trục ảo (cực $s = 0$ của $F(s)$ đã bị triệt tiêu bởi thừa số $s$), do đó FVT hợp lệ. Bước 3: $f(\infty) = \lim_{s\to 0} sF(s) = \dfrac{12}{2 \cdot 3} = 2$. (Đảo ngược IVT/FVT hoặc quên nhân $s$ trước khi lấy giới hạn là các lỗi hay gặp.) — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 20–21]**
- **Câu 43 (Dạng 5) — Đáp án: D** *(Độ khó: Trung bình)* — Nhận thấy $g(t) = f(t - 3)u(t - 3)$ với $a = 3$ và hàm gốc $f(t) = 2te^{-4t}$. Tra bảng biến đổi cho $te^{-at} \leftrightarrow \dfrac{1}{(s+a)^2}$, ta có: $F(s) = \mathcal{L}\{2te^{-4t}\} = \dfrac{2}{(s + 4)^2}$. Áp dụng tính chất dịch thời gian với độ trễ $a = 3$: $G(s) = e^{-3s}F(s) = \dfrac{2e^{-3s}}{(s + 4)^2}$ — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 18]**
- **Câu 44 (Dạng 5) — Đáp án: C** *(Độ khó: Trung bình)* — Biến đổi Laplace của hàm gốc $f(t) = \cos(5t)$ là: $F(s) = \dfrac{s}{s^2 + 5^2} = \dfrac{s}{s^2 + 25}$. Áp dụng tính chất dịch tần số với $a = 2$, thay toàn bộ biến $s$ bằng $(s + 2)$ ở cả tử số lẫn mẫu số: $H(s) = F(s + 2) = \dfrac{s + 2}{(s + 2)^2 + 25}$ — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 19]**
- **Câu 45 (Dạng 5) — Đáp án: D** *(Độ khó: Trung bình)* — Lấy biến đổi Laplace hai vế kèm điều kiện đầu $y(0) = 1$, $\dot{y}(0) = -2$: $\big[s^2Y(s) - s(1) - (-2)\big] + 3\big[sY(s) - 1\big] + 2Y(s) = \dfrac{4}{s}$. Thu gọn vế trái: $(s^2 + 3s + 2)Y(s) - s + 2 - 3 = \dfrac{4}{s} \implies (s^2 + 3s + 2)Y(s) = \dfrac{4}{s} + s + 1 = \dfrac{s^2 + s + 4}{s}$. Suy ra: $Y(s) = \dfrac{s^2 + s + 4}{s(s^2 + 3s + 2)}$ — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 26]**
- **Câu 46 (Dạng 5) — Đáp án: C** *(Độ khó: Trung bình)* — Ta có $sF(s) = \dfrac{6}{s^2 + 4}$. 1. IVT: $f(0^+) = \lim_{s\to\infty} \dfrac{6}{s^2 + 4} = 0$. 2. FVT yêu cầu **mọi** cực của $sF(s)$ phải nằm trong nửa mặt phẳng trái mở ($\operatorname{Re}(p) < 0$). Ở đây $sF(s)$ có hai cực $s = \pm j2$ nằm ngay trên trục ảo ($\operatorname{Re}(p) = 0$), không thỏa điều kiện FVT. Kiểm chứng miền thời gian: $f(t) = 1.5(1 - \cos 2t)$ dao động điều hòa duy trì từ $0$ đến $3$, không hội tụ về $1.5$. — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 21]**
- **Câu 47 (Dạng 5) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Hoàn thành bình phương mẫu số: $s^2 + 4s + 13 = (s+2)^2 + 3^2$. Bước 2: Tách tử số theo $(s+2)$: $2s + 10 = 2(s+2) + 6 = 2(s+2) + 2 \cdot 3$. Bước 3: Biến đổi ngược dùng tính chất dịch tần $\mathcal{L}\{e^{-at}g(t)\} = G(s+a)$ và bảng Laplace cơ bản: $f(t) = e^{-2t}(2\cos 3t + 2\sin 3t)$ với $t \ge 0$. (Quên chia cho $\omega = 3$ tạo ra $6\sin 3t$, quên trừ phần $2 \cdot 2 = 4$ tạo ra $\frac{10}{3}\sin 3t$, còn nhầm dấu dịch tần tạo ra $e^{+2t}$.) — **[Nguồn: Lecture 7 – Mục 7.2–7.4 / Slide 14, 19, 31]**
- **Câu 48 (Dạng 5) — Đáp án: D** *(Độ khó: Khó)* — Khai triển phân thức tối giản với ba cực thực phân biệt $s = -1, -2, -4$: $F(s) = \dfrac{A}{s + 1} + \dfrac{B}{s + 2} + \dfrac{C}{s + 4}$. Tính từng hệ số: - $A = \left.\dfrac{5s+14}{(s+2)(s+4)}\right|_{s=-1} = \dfrac{9}{(1)(3)} = 3$ - $B = \left.\dfrac{5s+14}{(s+1)(s+4)}\right|_{s=-2} = \dfrac{4}{(-1)(2)} = -2$ - $C = \left.\dfrac{5s+14}{(s+1)(s+2)}\right|_{s=-4} = \dfrac{-6}{(-3)(-2)} = -1$. Do đó $f(t) = 3e^{-t} - 2e^{-2t} - e^{-4t}$ với $t \ge 0$. Kiểm tra tại $t = 0$: $f(0) = 3 - 2 - 1 = 0$. — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 31]**
- **Câu 49 (Dạng 5) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Khai triển $F(s) = \dfrac{A}{s+2} + \dfrac{B}{(s+2)^2} + \dfrac{C}{s+3}$. Bước 2: Tìm hệ số che nghiệm: $B = \left.\dfrac{3s+11}{s+3}\right|_{s=-2} = \dfrac{5}{1} = 5$; $C = \left.\dfrac{3s+11}{(s+2)^2}\right|_{s=-3} = \dfrac{2}{1} = 2$; đồng nhất hệ số $s^2$ cho $A + C = 0 \Rightarrow A = -2$ (kiểm tra hệ số tự do: $6(-2)+3(5)+4(2)=11$). Bước 3: Biến đổi ngược từng phân thức (chú ý $\mathcal{L}^{-1}\{1/(s+2)^2\} = te^{-2t}$): $f(t) = -2e^{-2t} + 5te^{-2t} + 2e^{-3t}$ ($t \ge 0$), kiểm tra $f(0) = 0$. — **[Nguồn: Lecture 7 – Mục 7.2, 7.4 / Slide 14, 31]**
- **Câu 50 (Dạng 5) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Lấy Laplace hai vế kèm điều kiện đầu $y(0) = 2, \dot{y}(0) = -1$: $[s^2Y(s) - 2s + 1] + 5[sY(s) - 2] + 6Y(s) = 0 \Rightarrow (s^2+5s+6)Y(s) = 2s + 9$. Bước 2: Tách phân thức $Y(s) = \dfrac{2s+9}{(s+2)(s+3)} = \dfrac{A}{s+2} + \dfrac{B}{s+3}$ với $A = \dfrac{2(-2)+9}{1} = 5$ và $B = \dfrac{2(-3)+9}{-1} = -3$. Bước 3: Biến đổi ngược cho $y(t) = 5e^{-2t} - 3e^{-3t}$ ($t \ge 0$). Kiểm chứng: $y(0)=5-3=2$ và $\dot{y}(0)=-10+9=-1$ đúng tuyệt đối; gán thẳng điều kiện đầu vào hệ số mũ hoặc nhầm dấu $B$ đều sai. — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 25–31]**
- **Câu 51 (Dạng 6) — Đáp án: D** *(Độ khó: Dễ)* — So sánh bậc đa thức tử ($m$) và mẫu ($n$) của từng hàm truyền: - $G_1(s)$: $m = 1 < n = 2$ $\Rightarrow$ `strictly proper` (hợp thức chặt, khả thi vật lý). - $G_2(s)$: $m = 2 = n = 2$ $\Rightarrow$ `proper` (hợp thức, khả thi vật lý). - $G_3(s)$: $m = 3 > n = 2$ $\Rightarrow$ `improper` (không hợp thức, không khả thi vật lý). — **[Nguồn: Lecture 8 – Mục 8.2 / Slide 14]**
- **Câu 52 (Dạng 6) — Đáp án: D** *(Độ khó: Dễ)* — Tìm zero từ nghiệm đa thức tử $N(s) = 0$: $3(s - 2) = 0 \implies z = 2$. Tìm cực từ nghiệm phương trình đặc trưng $D(s) = 0$: $s^2 + 7s + 10 = (s + 2)(s + 5) = 0 \implies p_1 = -2,\; p_2 = -5$ — **[Nguồn: Lecture 8 – Mục 8.4 / Slide 20]**
- **Câu 53 (Dạng 6) — Đáp án: B** *(Độ khó: Trung bình)* — Chuyển phương trình sang miền Laplace (điều kiện đầu bằng $0$) và chia tử/mẫu cho hệ số bậc cao nhất $2$: $G(s) = \dfrac{100}{2s^2 + 12s + 50} = \dfrac{50}{s^2 + 6s + 25}$. So sánh mẫu số với dạng chuẩn $s^2 + 2\zeta\omega_n s + \omega_n^2$: - $\omega_n^2 = 25 \implies \omega_n = 5\text{ rad/s}$ - $2\zeta\omega_n = 6 \implies \zeta = \dfrac{6}{2 \times 5} = 0.6$. Độ lợi tĩnh DC gain: $K = G(0) = \dfrac{50}{25} = 2$. — **[Nguồn: Lecture 8 – Mục 8.3 / Slide 17]**
- **Câu 54 (Dạng 6) — Đáp án: C** *(Độ khó: Trung bình)* — Ba cực của hệ là $p_1 = -0.5$, $p_2 = -4$, $p_3 = -20$. Cực trội là cực nằm gần trục ảo $j\omega$ nhất (tắt dần chậm nhất): $p_d = -0.5$. Hằng số thời gian tương ứng: $\tau = \dfrac{1}{|\operatorname{Re}(p_d)|} = \dfrac{1}{0.5} = 2\text{ s}$. Thời gian xác lập xấp xỉ: - Tiêu chuẩn $2\%$: $t_s(2\%) \approx 4\tau = 8.0\text{ s}$ - Tiêu chuẩn $5\%$: $t_s(5\%) \approx 3\tau = 6.0\text{ s}$ — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 35]**
- **Câu 55 (Dạng 6) — Đáp án: C** *(Độ khó: Trung bình)* — Hệ có một zero tại $s = -3$ trùng với một cực tại $s = -3$ (đều nằm trong nửa trái mở nên ổn định). Triệt tiêu nhân tử $(s + 3)$: $G_r(s) = \dfrac{6}{(s + 1)(s + 6)} = \dfrac{6}{s^2 + 7s + 6}$. Hàm truyền rút gọn có bậc hiệu dụng là $2$ (hai cực $s = -1, -6$) và độ lợi tĩnh: $G_r(0) = \dfrac{6}{1 \cdot 6} = 1$ — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 33]**
- **Câu 56 (Dạng 6) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Biến đổi Laplace với điều kiện đầu bằng $0$: $(s^2+7s+12)Y(s) = (3s+15)U(s) \Rightarrow G(s) = \dfrac{3s+15}{s^2+7s+12} = \dfrac{3(s+5)}{(s+3)(s+4)}$. Bước 2: Nghiệm mẫu số cho các cực $s = -3, -4$; nghiệm tử số cho điểm không $s = -5$. Bước 3: Độ lợi tĩnh $G(0) = \dfrac{15}{12} = 1.25$ (tránh nhầm với hệ số bậc cao nhất của tử là $3$ hoặc đảo ngược $U/Y$). — **[Nguồn: Lecture 8 – Mục 8.2, 8.4 / Slide 12, 20–21]**
- **Câu 57 (Dạng 6) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Hai khối song song có hàm truyền tương đương $G(s) = G_1 + G_2 = \dfrac{4(s+3)+2(s+1)}{(s+1)(s+3)} = \dfrac{6s+14}{s^2+4s+3}$. Bước 2: Hồi tiếp âm đơn vị cho $T(s) = \dfrac{G(s)}{1+G(s)} = \dfrac{6s+14}{s^2+10s+17}$. Bước 3: Từ đa thức đặc tính $s^2 + 2\zeta\omega_n s + \omega_n^2 = s^2 + 10s + 17$, ta có $\omega_n = \sqrt{17} \approx 4.12\text{ rad/s}$ và $\zeta = \dfrac{10}{2\sqrt{17}} \approx 1.21 > 1$. Vì $\zeta > 1$ nên hệ ở chế độ **quá giảm chấn** (hai cực thực phân biệt $s \approx -2.17, -7.83$). — **[Nguồn: Lecture 8 – Mục 8.1, 8.3 / Slide 5–7, 17]**
- **Câu 58 (Dạng 6) — Đáp án: D** *(Độ khó: Khó)* — Nhánh tiến là tích nối tiếp của $C(s)$ và $G(s)$: $C(s)G(s) = \left(\dfrac{2s + 3}{s}\right)\left(\dfrac{2}{s + 1}\right) = \dfrac{4s + 6}{s^2 + s}$. Áp dụng công thức hồi tiếp âm đơn vị: $T(s) = \dfrac{C(s)G(s)}{1 + C(s)G(s)} = \dfrac{4s + 6}{s^2 + s + 4s + 6} = \dfrac{4s + 6}{s^2 + 5s + 6}$. Giải phương trình đặc trưng vòng kín $s^2 + 5s + 6 = (s + 2)(s + 3) = 0$ được hai cực vòng kín là $s = -2$ và $s = -3$. — **[Nguồn: Lecture 8 – Mục 8.1 / Slide 7]**
- **Câu 59 (Dạng 6) — Đáp án: C** *(Độ khó: Khó)* — Bước 1: Zero tại $s = -4$ cho nhân tử tử số $(s + 4)$; cặp cực phức $s = -2 \pm j4$ cho mẫu số $(s+2)^2 + 4^2 = s^2 + 4s + 20$. Vậy $G(s) = \dfrac{K(s+4)}{s^2+4s+20}$. Bước 2: Từ $G(0) = \dfrac{4K}{20} = 5 \Rightarrow K = 25$ (tránh nhầm $K = G(0) = 5$). Bước 3: Với cực $p = -2 \pm j4$, hằng số thời gian là $\tau = \dfrac{1}{|\operatorname{Re}(p)|} = \dfrac{1}{2} = 0.5\text{ s}$ và tần số dao động tắt dần là $\omega_d = |\operatorname{Im}(p)| = 4\text{ rad/s}$. — **[Nguồn: Lecture 8 – Mục 8.4–8.5 / Slide 21–22, 27, 37]**
- **Câu 60 (Dạng 6) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Từ cực $s = -0.25$ suy ra $\tau = \dfrac{1}{0.25} = 4\text{ s}$, giá trị xấp xỉ chuẩn là $4\tau = 16\text{ s}$. Bước 2: Áp dụng công thức chính xác $t_s = -\tau \ln(\Delta)$: với $\Delta = 0.01$, $t_s(1\%) = 4\ln(100) \approx 18.42\text{ s}$ (lớn hơn $4\tau$ một lượng $+2.42\text{ s}$, tức $+15.1\%$); với $\Delta = 0.10$, $t_s(10\%) = 4\ln(10) \approx 9.21\text{ s}$ (nhỏ hơn $4\tau$ một lượng $-6.79\text{ s}$, tức $-42.4\%$). (Dùng $\log_{10}$ thay vì $\ln$ sẽ ra sai $8\text{ s}$ và $4\text{ s}$; nhầm $t_s(10\%) = 3\tau$ ra $12\text{ s}$ cũng sai.) — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 36, 38]**
- **Câu 61 (Dạng 7) — Đáp án: C** *(Độ khó: Dễ)* — Theo điều kiện cần Routh–Hurwitz, mọi hệ số từ $a_0$ đến $a_n$ phải hiện diện và cùng dấu. Phương trình $s^3 + 4s + 8 = 0$ bị khuyết số hạng bậc 2 ($a_2 = 0$), nên hệ chắc chắn không ổn định (thực tế có 2 cực RHP: $0.682 \pm j2.323$ và 1 cực LHP: $-1.365$). Ba phương trình còn lại đều có nghiệm nằm hoàn toàn trong LHP. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 27]**
- **Câu 62 (Dạng 7) — Đáp án: B** *(Độ khó: Dễ)* — Lập bảng Routh: - Hàng $s^3$: $1,\; 3$ - Hàng $s^2$: $2,\; 10$ - Hàng $s^1$: $b_1 = \frac{2\cdot 3 - 1\cdot 10}{2} = -2$ - Hàng $s^0$: $c_1 = 10$. Cột 1 lần lượt là $1,\; 2,\; -2,\; 10$, có 2 lần đổi dấu ($+2 \to -2$ và $-2 \to +10$). Vậy hệ không ổn định và có đúng 2 cực RHP (kiểm tra nghiệm: $-2.445$ và $0.223 \pm j2.010$). — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 33]**
- **Câu 63 (Dạng 7) — Đáp án: B** *(Độ khó: Dễ)* — Bước 1: Hệ (I) có tất cả cực nằm hẳn trong LHP ($\operatorname{Re}(s_i) < 0$) nên **Ổn định**. Bước 2: Hệ (II) có cực đơn tại $s = 0$ và các cực khác ở LHP nên **Ổn định biên**. Bước 3: Hệ (III) có cực **kép** (lặp) tại $s = 0$ làm đáp ứng tăng tuyến tính theo $t$ nên **Không ổn định**. Bước 4: Hệ (IV) có cặp cực đơn $\pm j4$ trên trục $j\omega$ và cực $-1$ ở LHP nên **Ổn định biên**. Bẫy nhiễu là nhầm cực kép tại gốc thành ổn định biên. — **[Nguồn: Lecture 9 – Mục 9.3 / Slide 13–16]**
- **Câu 64 (Dạng 7) — Đáp án: B** *(Độ khó: Trung bình)* — Lập bảng Routh: - Hàng $s^4$: $1,\; 2,\; 3$ - Hàng $s^3$: $1,\; 5,\; 0$ - Hàng $s^2$: $b_1 = \frac{1\cdot 2 - 1\cdot 5}{1} = -3$, $b_2 = \frac{1\cdot 3 - 1\cdot 0}{1} = 3$ - Hàng $s^1$: $c_1 = \frac{(-3)\cdot 5 - 1\cdot 3}{-3} = \frac{-18}{-3} = 6$ - Hàng $s^0$: $d_1 = 3$. Cột 1 là $[1,\; 1,\; -3,\; 6,\; 3]$, đổi dấu 2 lần ($+1 \to -3$ và $-3 \to +6$), nên hệ có 2 cực RHP. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 33]**
- **Câu 65 (Dạng 7) — Đáp án: A** *(Độ khó: Trung bình)* — Lập bảng Routh: - Hàng $s^4$: $1,\; 11,\; 18$ - Hàng $s^3$: $2,\; 18,\; 0$ - Hàng $s^2$: $b_1 = \frac{2\cdot 11 - 1\cdot 18}{2} = 2$, $b_2 = \frac{2\cdot 18 - 0}{2} = 18$ - Hàng $s^1$: $c_1 = \frac{2\cdot 18 - 2\cdot 18}{2} = 0$ (cả hàng bằng $0$ — trường hợp đặc biệt 2). Lập đa thức phụ từ hàng $s^2$: $A(s) = 2s^2 + 18 = 0 \implies s = \pm j3$ (tần số dao động $\omega = 3\text{ rad/s}$). Lấy đạo hàm: $\frac{dA}{ds} = 4s$, thay hàng $s^1$ bởi $4$, hàng $s^0$ bằng $18$. Cột 1 sau thay thế là $[1,\; 2,\; 2,\; 4,\; 18]$ (không đổi dấu), nên 2 cực còn lại ở LHP ($-1 \pm j1$). Hệ ổn định biên với $\omega = 3\text{ rad/s}$. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 37]**
- **Câu 66 (Dạng 7) — Đáp án: A** *(Độ khó: Trung bình)* — 1. Phương trình đặc trưng: $s(s+3)(s+5) + K = 0 \iff s^3 + 8s^2 + 15s + K = 0$. 2. Lập bảng Routh: - Hàng $s^3$: $1,\; 15$ - Hàng $s^2$: $8,\; K$ - Hàng $s^1$: $\frac{8\cdot 15 - K}{8} = \frac{120 - K}{8}$ - Hàng $s^0$: $K$ 3. Điều kiện ổn định: $K > 0$ và $120 - K > 0 \iff 0 < K < 120$. 4. Tại biên ổn định $K = 120$, hàng $s^1$ bằng $0$; đa thức phụ từ hàng $s^2$ là $A(s) = 8s^2 + 120 = 0 \implies s^2 = -15 \implies s = \pm j\sqrt{15}$, do đó $\omega_u = \sqrt{15}\text{ rad/s} \approx 3.87\text{ rad/s}$. — **[Nguồn: Lecture 9 – Mục 9.6 / Slide 40]**
- **Câu 67 (Dạng 7) — Đáp án: A** *(Độ khó: Trung bình)* — Bước 1: Lập phương trình đặc trưng vòng kín $1 + C(s)G(s) = 0 \Leftrightarrow 1 + \left(K_p + \dfrac{K_i}{s}\right)\dfrac{1}{s - 3} = 0$. Bước 2: Quy đồng thu được $s(s - 3) + K_p s + K_i = 0 \Leftrightarrow s^2 + (K_p - 3)s + K_i = 0$. Bước 3: Với đa thức bậc 2 có hệ số bậc cao nhất dương, hệ ổn định tiệm cận khi và chỉ khi mọi hệ số đều dương: $K_p - 3 > 0$ và $K_i > 0$, tức $K_p > 3$ và $K_i > 0$. — **[Nguồn: Lecture 9 – Mục 9.6–9.8 / Slide 49]**
- **Câu 68 (Dạng 7) — Đáp án: B** *(Độ khó: Khó)* — Lập bảng Routh: - Hàng $s^4$: $1,\; 6,\; K$ - Hàng $s^3$: $4,\; 8,\; 0$ - Hàng $s^2$: $b_1 = \frac{4\cdot 6 - 1\cdot 8}{4} = 4$, $b_2 = \frac{4\cdot K - 0}{4} = K$ - Hàng $s^1$: $c_1 = \frac{4\cdot 8 - 4\cdot K}{4} = 8 - K$ - Hàng $s^0$: $d_1 = K$. Mọi phần tử cột 1 dương khi và chỉ khi $8 - K > 0$ và $K > 0 \iff 0 < K < 8$ (tại $K = 8$, $A(s) = 4s^2 + 8 = 0 \implies s = \pm j\sqrt{2}$). — **[Nguồn: Lecture 9 – Mục 9.6 / Slide 40]**
- **Câu 69 (Dạng 7) — Đáp án: C** *(Độ khó: Khó)* — Bước 1: Khai triển mẫu số $(s - 1)(s + 2)(s + 3) = s^3 + 4s^2 + s - 6$. Bước 2: Phương trình đặc trưng vòng kín là $s^3 + 4s^2 + (1 + K_d)s + (K_p - 6) = 0$. Bước 3: Bảng Routh có cột 1 là $[1,\; 4,\; \frac{4(1 + K_d) - (K_p - 6)}{4},\; K_p - 6]$. Bước 4: Điều kiện cột 1 cùng dương là $K_p - 6 > 0 \Leftrightarrow K_p > 6$ và $4(1 + K_d) - (K_p - 6) > 0 \Leftrightarrow 4K_d - K_p > -10$. Kiểm chứng nghiệm: tại $(K_d = 2, K_p = 10)$ các cực đều có phần thực âm; tại $(K_d = 1, K_p = 14)$ nằm đúng trên biên với cặp cực $\pm j\sqrt{2}$ và cực $-4$; tại $(K_d = 2, K_p = 20)$ xuất hiện cực RHP. — **[Nguồn: Lecture 9 – Mục 9.6–9.8 / Slide 43–44, 50]**
- **Câu 70 (Dạng 7) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Hàng $s^5$ là $[1, 2, 9]$ và hàng $s^4$ là $[1, 2, 9]$ nên hàng $s^3$ bằng $[0, 0, 0]$. Bước 2: Lập đa thức phụ từ hàng $s^4$: $A(s) = s^4 + 2s^2 + 9$, đạo hàm $A'(s) = 4s^3 + 4s$, thay vào hàng $s^3$ là $[4, 4, 0]$. Bước 3: Tính tiếp thu được hàng $s^2$: $[1, 9, 0]$; hàng $s^1$: $[(1\cdot 4 - 4\cdot 9)/1, 0] = [-32, 0]$; hàng $s^0$: $[9, 0]$. Bước 4: Cột 1 là $[1, 1, 4, 1, -32, 9]$ có **2 lần đổi dấu** nên hệ có đúng **2 cực RHP** và **không ổn định**. Nghiệm của $A(s) = 0$ là $\pm 1 \pm j\sqrt{2}$ (và cực còn lại là $-1$), bác bỏ hiểu nhầm rằng hàng toàn $0$ luôn cho hệ ổn định biên. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 36–37]**
- **Câu 71 (Dạng 8) — Đáp án: D** *(Độ khó: Dễ)* — 1. Từ $POT \le 10\%$ ($0.1$): $\zeta \ge \frac{-\ln(0.1)}{\sqrt{\pi^2 + (\ln 0.1)^2}} = \frac{2.3026}{\sqrt{9.8696 + 5.3019}} \approx 0.591 \implies \zeta \ge 0.59$ (góc $|\theta| \le \arccos(0.591) \approx 53.8^\circ$). 2. Từ $t_r \le 0.5\text{ s}$: $\omega_n \ge \frac{1.8}{0.5} = 3.6\text{ rad/s}$. 3. Từ $t_s(2\%) \le 1.0\text{ s}$: $\sigma = \zeta\omega_n \ge \frac{4}{1.0} = 4.0\text{ rad/s}$ (tức $\operatorname{Re}(s) \le -4.0$). — **[Nguồn: Lecture 10 – Mục 3 / Slide 17]**
- **Câu 72 (Dạng 8) — Đáp án: C** *(Độ khó: Dễ)* — 1. Đa thức đặc trưng mong muốn: $D^*(s) = (s + 4)^2 + 3^2 = s^2 + 8s + 25$. 2. Đa thức đặc trưng thực tế: $D_{cl}(s) = s(s+3) + 5(K_d s + K_p) = s^2 + (3 + 5K_d)s + 5K_p$. 3. So khớp hệ số: - $3 + 5K_d = 8 \implies K_d = 1.0$ - $5K_p = 25 \implies K_p = 5.0$ 4. Zero của bộ điều khiển PD $G_c(s) = K_p + K_d s = 0 \implies z = -\frac{K_p}{K_d} = -\frac{5.0}{1.0} = -5.0$. — **[Nguồn: Lecture 10 – Mục 4 / Slide 28]**
- **Câu 73 (Dạng 8) — Đáp án: B** *(Độ khó: Dễ)* — 1. Kiểm tra ổn định: Hệ A có $D_{cl,A}(s) = s^2 + 8s + 30$ (mọi hệ số dương, ổn định); Hệ B có $D_{cl,B}(s) = s^2 + 6s + 24$ (ổn định). Do đó áp dụng được công thức sai số xác lập. 2. Hệ A (Loại 0, $G_{pA}(0) = \frac{6}{2\cdot 3} = 1$) dùng PD vẫn còn sai số xác lập khác $0$: $e_{ss,A} = \frac{1}{1 + K_p G_{pA}(0)} = \frac{1}{1 + 4\cdot 1} = 0.2$. 3. Hệ B (Loại 1, có sẵn cực tại gốc tọa độ) đạt $e_{ss,B} = 0$ ngay với bộ điều khiển P/PD. — **[Nguồn: Lecture 10 – Mục 4 / Slide 23, 25]**
- **Câu 74 (Dạng 8) — Đáp án: D** *(Độ khó: Trung bình)* — 1. Đa thức đặc trưng mong muốn: $D^*(s) = (s + 3)^2 + 4^2 = s^2 + 6s + 25$. 2. Đa thức đặc trưng thực tế: $D_{cl}(s) = s(s+2) + 4(K_p s + K_i) = s^2 + (2 + 4K_p)s + 4K_i$. 3. So khớp hệ số: - $2 + 4K_p = 6 \implies K_p = 1.0$ - $4K_i = 25 \implies K_i = 6.25$ 4. Zero của bộ PI: $K_p s + K_i = 0 \implies z = -\frac{K_i}{K_p} = -6.25$. — **[Nguồn: Lecture 10 – Mục 4 / Slide 21]**
- **Câu 75 (Dạng 8) — Đáp án: D** *(Độ khó: Trung bình)* — 1. Cặp cực trội có $|\operatorname{Re}(p_{\text{trội}})| = 3$, $\omega_d = 4$, $\omega_n = 5$. Quy tắc đặt cực không trội dựa trên phần thực: $|\operatorname{Re}(p_3)| \ge (4\text{–}5)\times 3 = 12\text{–}15$ (không nhân với $\omega_n$ hay $\omega_d$). 2. Chọn ngưỡng $5\times$: $p_3 = -15$. 3. Khai triển $D^*(s) = (s^2 + 6s + 25)(s + 15) = s^3 + (6 + 15)s^2 + (25 + 90)s + 375 = s^3 + 21s^2 + 115s + 375$. — **[Nguồn: Lecture 10 – Mục 4 / Slide 33]**
- **Câu 76 (Dạng 8) — Đáp án: A** *(Độ khó: Trung bình)* — 1. Phương trình đặc trưng: $s^2 + 4s + K_p = 0$. Đồng nhất với dạng chuẩn bậc 2 $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$: - $2\zeta\omega_n = 4$. Với $\zeta = 0.5$: $\omega_n = \frac{4}{2\cdot 0.5} = 4\text{ rad/s}$. - $K_p = \omega_n^2 = 16$. 2. Thời gian xác lập ($2\%$): $t_s(2\%) = \frac{4}{\zeta\omega_n} = \frac{4}{2} = 2.0\text{ s}$. 3. Độ vọt lố: $POT = e^{-\frac{0.5\pi}{\sqrt{1 - 0.5^2}}} \times 100\% = e^{-\frac{\pi}{\sqrt{3}}} \times 100\% \approx 16.30\%$. — **[Nguồn: Lecture 10 – Mục 4 / Slide 26]**
- **Câu 77 (Dạng 8) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Điều kiện miền khả thi đòi hỏi đồng thời $\sigma \ge 4.0$, $\omega_n = \sqrt{\sigma^2 + \omega_d^2} \ge 5.0\text{ rad/s}$ và $\zeta = \sigma/\omega_n \ge 0.50$. Bước 2: Kiểm tra từng cặp cực: $-4.5 \pm j3.0$ cho $\sigma = 4.5 \ge 4.0$, $\omega_n = \sqrt{29.25} \approx 5.41 \ge 5.0$ và $\zeta \approx 0.832 \ge 0.50$ (đạt cả ba). Bước 3: Loại các cặp nhiễu vi phạm từng tiêu chí riêng lẻ: $-3.5 \pm j4.0$ vi phạm $t_s$ ($\sigma = 3.5 < 4.0$); $-4.2 \pm j1.5$ vi phạm $t_r$ ($\omega_n \approx 4.46 < 5.0$); $-4.0 \pm j7.5$ vi phạm $POT$ ($\omega_n = 8.5$ nên $\zeta \approx 0.471 < 0.50$). — **[Nguồn: Lecture 10 – Mục 3 / Slide 13–18]**
- **Câu 78 (Dạng 8) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Tính độ lợi tĩnh đối tượng $G_p(0) = \dfrac{4}{1\cdot 2} = 2$. Với bộ P/PD có $G_c(0) = K_p$, sai số xác lập với nấc đơn vị là $e_{ss} = \dfrac{1}{1 + K_p G_p(0)} = \dfrac{1}{1 + 2K_p}$. Bước 2: Giải $\dfrac{1}{1 + 2K_p} \le 0.05 \Leftrightarrow 1 + 2K_p \ge 20 \Leftrightarrow K_p \ge 9.5$, suy ra $K_{p,\min} = 9.5$. Bước 3: Với cặp cực trội $-3 \pm j3$, ta có $\sigma = \zeta\omega_n = 3$, nên theo tiêu chuẩn $5\%$: $t_s(5\%) = \dfrac{3}{\zeta\omega_n} = \dfrac{3}{3} = 1.00\text{ s}$ (tránh nhầm công thức $2\%$ là $4/3 \approx 1.33\text{ s}$). — **[Nguồn: Lecture 10 – Mục 2, 4 / Slide 10, 23]**
- **Câu 79 (Dạng 8) — Đáp án: C** *(Độ khó: Khó)* — Bước 1: Đa thức đặc trưng mong muốn là $D^*(s) = (s^2 + 6s + 25)(s + 12) = s^3 + 18s^2 + 97s + 300$. Bước 2: Phương trình đặc trưng vòng kín là $s(s + 1)(s + 3) + 5(K_d s^2 + K_p s + K_i) = 0 \Leftrightarrow s^3 + (4 + 5K_d)s^2 + (3 + 5K_p)s + 5K_i = 0$. Bước 3: Đồng nhất từng hệ số: $4 + 5K_d = 18 \Rightarrow K_d = 2.8$; $3 + 5K_p = 97 \Rightarrow K_p = 18.8$; $5K_i = 300 \Rightarrow K_i = 60.0$. — **[Nguồn: Lecture 10 – Mục 4, 6 / Slide 22, 33, 45]**
- **Câu 80 (Dạng 8) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Phương trình đặc trưng vòng kín là $s(s^2 + 6s + 8) + 4(K_d s^2 + K_p s + K_i) = s^3 + (6 + 4K_d)s^2 + (8 + 4K_p)s + 4K_i = 0$. Bước 2: Với $p_3 = -4$ ($2\times$): $D^*_1(s) = (s^2 + 4s + 8)(s + 4) = s^3 + 8s^2 + 24s + 32 \Rightarrow (K_p, K_i, K_d) = (4, 8, 0.5)$. Bước 3: Khi dời sang $p_3 = -10$ ($5\times$): $D^*_2(s) = (s^2 + 4s + 8)(s + 10) = s^3 + 14s^2 + 48s + 80 \Rightarrow 6 + 4K_d = 14 \Rightarrow K_d = 2$; $8 + 4K_p = 48 \Rightarrow K_p = 10$; $4K_i = 80 \Rightarrow K_i = 20$. Bước 4: Hàm truyền PID là $G_c(s) = \dfrac{K_d s^2 + K_p s + K_i}{s}$, nên lệnh MATLAB đúng là `Gc = tf([2 10 20], [1 0])`. — **[Nguồn: Lecture 10 – Mục 4, 6 / Slide 34, 41–45]**
- **Câu 81 (Dạng 9) — Đáp án: B** *(Độ khó: Dễ)* — Rút các tần số gãy ra ngoài từng nhân tử: $G(s) = \frac{20\cdot 3\,(1 + s/3)}{s\cdot 6\,(1 + s/6)\cdot 10\,(1 + s/10)} = \frac{60}{60}\cdot\frac{1 + s/3}{s(1 + s/6)(1 + s/10)} = \frac{1(1 + s/3)}{s(1 + s/6)(1 + s/10)}$. Do đó $K = 1$, và mức biên độ tại $\omega = 1\text{ rad/s}$ trên đường tiệm cận ban đầu là $20\log_{10}(1) = 0\text{ dB}$. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 16]**
- **Câu 82 (Dạng 9) — Đáp án: C** *(Độ khó: Dễ)* — Các tần số gãy gồm: zero kép tại $\omega_z = 1$, cực đơn tại $\omega_p = 5$, và cặp cực phức có $\omega_n = \sqrt{100} = 10\text{ rad/s}$. Tại $\omega = 20\text{ rad/s}$, mọi nhân tử đều đã đi qua tần số gãy. Cộng dồn độ dốc: - Khâu $1/s$: $-20\text{ dB/dec}$ - Zero kép $(1 + s)^2$: $+40\text{ dB/dec}$ - Cực đơn $1/(1 + s/5)$: $-20\text{ dB/dec}$ - Cặp cực phức $1/(1 + 0.08s + s^2/100)$: $-40\text{ dB/dec}$. Tổng độ dốc: $-20 + 40 - 20 - 40 = -40\text{ dB/dec}$. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 26]**
- **Câu 83 (Dạng 9) — Đáp án: D** *(Độ khó: Dễ)* — Thay $s = j\omega = j4$ vào $G(s)$: $G(j4) = \frac{10}{4 + j4}$. - Biên độ: $|G(j4)| = \frac{10}{\sqrt{4^2 + 4^2}} = \frac{10}{4\sqrt{2}} = \frac{5}{2\sqrt{2}} \approx 1.768$. - Pha: $\angle G(j4) = -\arctan(4/4) = -45^\circ$. Do ngõ vào có biên độ $X = 2$, đáp ứng xác lập là: $y_{ss}(t) = 2\cdot\frac{5}{2\sqrt{2}}\sin(4t - 45^\circ) = \frac{5}{\sqrt{2}}\sin(4t - 45^\circ) \approx 3.54\sin(4t - 45^\circ)$. — **[Nguồn: Lecture 11 – Mục 11.2 / Slide 12]**
- **Câu 84 (Dạng 9) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Độ lợi DC là $\lvert G(0)\rvert = 20/5 = 4$, đổi sang decibel thu được $20\log_{10}(4) \approx 12.04\text{ dB}$ (tránh lấy nhầm tử số $20$). Bước 2: Giải mức $-3\text{ dB}$: $\dfrac{20}{\sqrt{\omega_{BW}^2 + 25}} = \dfrac{4}{\sqrt{2}} \Rightarrow \omega_{BW} = 5\text{ rad/s}$. Bước 3: Góc pha tại tần số góc $\omega_{BW} = 5$ là $\angle G(j5) = -\arctan(5/5) = -45^\circ$. — **[Nguồn: Lecture 11 – Mục 11.4 / Slide 44]**
- **Câu 85 (Dạng 9) — Đáp án: A** *(Độ khó: Trung bình)* — 1. Khâu tích phân $1/s$ đóng góp pha hằng $-90^\circ$. 2. Khâu cực đơn $\frac{1}{1 + s/10}$ có $\omega_p = 10\text{ rad/s}$, nên đường dốc pha tiệm cận có độ dốc $-45^\circ/\text{dec}$ trên đoạn $[\omega_p/10,\; 10\omega_p] = [1,\; 100]\text{ rad/s}$. 3. Nội suy tuyến tính tại $\omega = \sqrt{10}$: $\varphi_p(\sqrt{10}) = 0^\circ + (-45^\circ)\cdot\log_{10}\!\left(\frac{\sqrt{10}}{1}\right) = -45^\circ \cdot 0.5 = -22.5^\circ$. 4. Pha tiệm cận tổng cộng: $-90^\circ + (-22.5^\circ) = -112.5^\circ$. (Giá trị pha chính xác là $-107.55^\circ$.) — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 36]**
- **Câu 86 (Dạng 9) — Đáp án: A** *(Độ khó: Trung bình)* — 1. Đồng nhất mẫu với $s^2 + 2\zeta\omega_n s + \omega_n^2$: $\omega_n = 10\text{ rad/s}$, $2\zeta\omega_n = 8 \implies \zeta = 0.4$. 2. Kiểm tra điều kiện tồn tại cộng hưởng: $\zeta = 0.4 < 1/\sqrt{2} \approx 0.707$ (thỏa). 3. Tần số cộng hưởng: $\omega_r = \omega_n\sqrt{1 - 2\zeta^2} = 10\sqrt{1 - 0.32} = 10\sqrt{0.68} \approx 8.25\text{ rad/s}$. 4. Đỉnh cộng hưởng: $M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} = \frac{1}{0.8\sqrt{0.84}} \approx 1.364$, tương ứng $20\log_{10}(1.364) \approx 2.70\text{ dB}$. — **[Nguồn: Lecture 11 – Mục 11.4 / Slide 43]**
- **Câu 87 (Dạng 9) — Đáp án: D** *(Độ khó: Trung bình)* — Trong hàm `margin(sys)` của MATLAB: - `Gm` trả về giá trị **tuyến tính**, nên $\text{GM}_{\text{dB}} = 20\log_{10}(4.0) \approx 12.04\text{ dB}$ (không phải $4.0\text{ dB}$). - `Wcg` là tần số cắt pha $\omega_{pc} = 6.2\text{ rad/s}$ (nơi pha đạt $-180^\circ$). - `Wcp` là tần số cắt biên $\omega_{gc} = 2.8\text{ rad/s}$ (nơi biên độ đạt $0\text{ dB}$). - `Pm` tính theo độ: $\text{PM} = 180^\circ + \angle G(j\omega_{gc}) = 38.5^\circ \implies \angle G(j2.8) = 38.5^\circ - 180^\circ = -141.5^\circ$. — **[Nguồn: Lecture 11 – Mục 11.6 / Slide 55–56]**
- **Câu 88 (Dạng 9) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Hệ đã ở dạng chuẩn Bode với $K = 100$ ($40\text{ dB}$) và một cực tại gốc nên đường tiệm cận ban đầu qua $(1,\; 40\text{ dB})$ với độ dốc $-20\text{ dB/dec}$. Bước 2: Trên đoạn $[1, 2]$, $M(2) = 40 - 20\log_{10}(2) \approx 33.98\text{ dB}$. Bước 3: Sau cực $\omega_{p1} = 2$, độ dốc đổi thành $-40\text{ dB/dec}$, nên $M(5) = 33.98 - 40\log_{10}(5/2) \approx 18.06 \approx 18.1\text{ dB}$. Bước 4: Sau zero $\omega_z = 5$, độ dốc đổi thành $-20\text{ dB/dec}$, nên $M(20) = 18.06 - 20\log_{10}(20/5) \approx 6.02 \approx 6.0\text{ dB}$. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 25–31]**
- **Câu 89 (Dạng 9) — Đáp án: C** *(Độ khó: Khó)* — Bước 1: Góc pha $\angle G(j\omega) = -90^\circ - 2\arctan(\omega/4) = -180^\circ \Rightarrow \arctan(\omega_{pc}/4) = 45^\circ \Rightarrow \omega_{pc} = 4\text{ rad/s}$. Bước 2: Biên độ tại $\omega_{pc}$ là $\lvert G(j4)\rvert = \dfrac{K}{4\cdot (\sqrt{2})^2} = \dfrac{K}{8}$. Ở biên ổn định ($\text{GM} = 0\text{ dB} \Leftrightarrow \lvert G(j4)\rvert = 1$) suy ra $K_{\max} = 8.00$. Bước 3: Để đạt $\text{GM} = 6\text{ dB}$ (tương ứng hệ số biên độ tuyến tính `Gm` $= 10^{6/20} \approx 1.9953$), chọn $K = K_{\max}/10^{6/20} = 8/1.9953 \approx 4.01$ (lưu ý hàm MATLAB `margin(sys)` trả về `Gm` tuyến tính nên cần tính `20*log10(Gm)`). — **[Nguồn: Lecture 11 – Mục 11.5 / Slide 48–50]**
- **Câu 90 (Dạng 9) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Tại $\omega = 4\text{ rad/s}$, $G(j4) = \dfrac{-5(1 + j2)}{1 + j0.2}$. Biên độ chính xác là $\lvert G(j4)\rvert = 5\sqrt{\dfrac{1 + 4}{1 + 0.04}} = 5\sqrt{\dfrac{5}{1.04}} \approx 10.9632$, tức $20\log_{10}(10.9632) \approx 20.80\text{ dB}$. Bước 2: Góc pha phần phân thức là $\arctan(2) - \arctan(0.2) \approx 63.43^\circ - 11.31^\circ = +52.13^\circ$ (cũng chính là pha khi $K = +5$). Bước 3: Vì $K = -5 < 0$ đóng góp hằng số $\pm 180^\circ$, góc pha chính xác là $-180^\circ + 52.13^\circ = -127.87^\circ$ (trong khi đường pha tiệm cận ở đoạn $[2, 20]$ là $-135^\circ$ thay vì $+45^\circ$), còn biên độ chỉ phụ thuộc $\lvert K\rvert$ nên giữ nguyên so với $K = +5$. — **[Nguồn: Lecture 11 – Mục 11.2–11.3 / Slide 12, 32, 36]**
- **Câu 91 (Dạng 10) — Đáp án: A** *(Độ khó: Dễ)* — Áp dụng công thức quy đổi vòng dòng $4\text{–}20\text{ mA}$: $I = 4 + 16\frac{x}{x_{FS}} = 4 + 16\times\frac{6.25}{10} = 14.0\text{ mA}$. Điện áp rơi trên điện trở $R = 250\,\Omega$: $V = I \cdot R = (14.0 \times 10^{-3}) \times 250 = 3.500\text{ V}$ — **[Nguồn: Lecture 12 – Mục 12.1 / Slide 13]**
- **Câu 92 (Dạng 10) — Đáp án: C** *(Độ khó: Dễ)* — Số xung trên một vòng sau giải mã $\times 4$ là $N = 4 \cdot \text{PPR} = 2000$ xung/vòng. Độ phân giải góc: $\Delta\theta = \frac{360^\circ}{4 \cdot \text{PPR}} = \frac{360^\circ}{2000} = 0.18^\circ$. Vận tốc góc của trục: $\omega = \frac{2\pi\Delta N}{4 \cdot \text{PPR} \cdot T} = \frac{2\pi \times 250}{2000 \times 0.05} = 5\pi \approx 15.71\text{ rad/s}$ — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 19]**
- **Câu 93 (Dạng 10) — Đáp án: D** *(Độ khó: Dễ)* — Tính hệ số hiệu chuẩn $G$: $G = \frac{x_2 - x_1}{y_2 - y_1} = \frac{100 - 0}{4.50 - 0.50} = 25^\circ\text{C/V}$. Giá trị nhiệt độ thực ứng với $y = 2.90\text{ V}$: $x = x_1 + G(y - y_1) = 0 + 25(2.90 - 0.50) = 60.0^\circ\text{C}$ — **[Nguồn: Lecture 12 – Mục 12.3 / Slide 73]**
- **Câu 94 (Dạng 10) — Đáp án: C** *(Độ khó: Dễ)* — Với các nguồn sai số độc lập, sai số tổng cộng theo căn bậc hai tổng bình phương (RSS): $e_{tot} = \sqrt{e_1^2 + e_2^2 + e_3^2} = \sqrt{0.6^2 + 0.8^2 + 0.5^2} = \sqrt{1.25} \approx 1.12\%\text{ FS}$. Sai số trường hợp xấu nhất là tổng tuyến tính: $e_{wc} = e_1 + e_2 + e_3 = 0.6 + 0.8 + 0.5 = 1.90\%\text{ FS}$ — **[Nguồn: Lecture 12 – Mục 12.3 / Slide 76]**
- **Câu 95 (Dạng 10) — Đáp án: C** *(Độ khó: Dễ)* — Cầu cân bằng khi tỷ số điện áp hai nhánh bằng nhau: $\frac{R_2}{R_1 + R_2} = \frac{R_4}{R_3 + R_4} \iff R_1 R_4 = R_2 R_3$. Suy ra: $R_4 = \frac{R_2 R_3}{R_1} = \frac{180 \times 200}{120} = 300.0\,\Omega$ — **[Nguồn: Lecture 12 – Mục 12.4 / Slide 89]**
- **Câu 96 (Dạng 10) — Đáp án: A** *(Độ khó: Dễ)* — Áp dụng quy ước chia $2^N$ cho bộ ADC ($2^8 = 256$): $q = \frac{V_{ref}}{2^N} = \frac{5.12}{256} = 0.020\text{ V} = 20.00\text{ mV}$. Biên độ sai số lượng tử cực đại: $|e_q|_{max} = \frac{q}{2} = 10.00\text{ mV}$. Tỷ số tín hiệu trên nhiễu lý tưởng: $\text{SNR} = 6.02N + 1.76 = 6.02 \times 8 + 1.76 = 49.92\text{ dB}$ — **[Nguồn: Lecture 12 – Mục 12.6 / Slide 121, 123]**
- **Câu 97 (Dạng 10) — Đáp án: C** *(Độ khó: Trung bình)* — Với nhiệt điện trở NTC, bắt buộc đổi nhiệt độ sang Kelvin: $T_0 = 25 + 273.15 = 298.15\text{ K}$ và $T = 50 + 273.15 = 323.15\text{ K}$: $R_{\text{NTC}}(T) = R_0\exp\!\left[\beta\left(\frac{1}{T} - \frac{1}{T_0}\right)\right] = 10\exp\!\left[3950\left(\frac{1}{323.15} - \frac{1}{298.15}\right)\right] \approx 3.59\text{ k}\Omega$. Với RTD Pt100 ($R_{0,\text{Pt}} = 100\,\Omega$ tại $0^\circ\text{C}$): $R_{\text{Pt}}(50) = 100(1 + 0.00385 \times 50) = 119.25\,\Omega$ — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 25, 27]**
- **Câu 98 (Dạng 10) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Tính vận tốc âm thanh có bù nhiệt tại $T = 30^\circ\text{C}$: $c = 331.3 + 0.606 \times 30 = 349.48\text{ m/s}$. Bước 2: Đổi $t = 2900\,\mu\text{s} = 2.9 \times 10^{-3}\text{ s}$ và chia đôi cho quãng đường đi–về: $d = \frac{ct}{2} = \frac{349.48 \times 0.0029}{2} = 0.5067\text{ m} = 50.67\text{ cm}$. Bước 3: Khoảng cách gần đúng là $d_{\text{gần đúng}} = 2900 / 58.0 = 50.00\text{ cm}$, suy ra độ lệch $\Delta d = 50.67 - 50.00 = +0.67\text{ cm}$. Các kết quả nhiễu bắt nguồn từ quên chia $2$, tính nhầm ở $20^\circ\text{C}$ hoặc trừ sai dấu số hạng nhiệt độ. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 21, 43–44]**
- **Câu 99 (Dạng 10) — Đáp án: B** *(Độ khó: Khó)* — Bước 1: Mạch khuếch đại không đảo có $G = 1 + R_f/R_i \Rightarrow R_f = (G - 1)R_i = (25 - 1) \times 2 = 48.0\text{ k}\Omega$ (khác với mạch đảo lấy $G R_i = 50\text{ k}\Omega$). Bước 2: Tần số cắt băng thông là $f_{-3\text{dB}} = \text{GBW}/G = 1000 / 25 = 40.0\text{ kHz}$. Bước 3: Do hiệu ứng tải (loading effect), tải $R_L$ mắc song song với $R_2$ tạo $R_2 \parallel R_L = (10 \times 10)/(10 + 10) = 5\text{ k}\Omega$, nên điện áp thực trên tải là $V_{\text{tải}} = 10 \times \frac{5}{10 + 5} = 3.33\text{ V}$ thay vì $5.00\text{ V}$ khi không tải. — **[Nguồn: Lecture 12 – Mục 12.4 / Slide 82, 88, 95]**
- **Câu 100 (Dạng 10) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Áp dụng quy ước ADC chia $2^N$: $\frac{V_{ref}}{\text{res}} = \frac{5}{0.0015} = 3333.3 \le 2^N \Rightarrow N = 12\text{ bit}$ (vì $2^{11} = 2048$ chưa đủ, $2^{12} = 4096$). Bước 2: Bước lượng tử $q = 5/4096 = 1.221\text{ mV}$, sai số hiệu dụng $e_{rms} = q/\sqrt{12} \approx 0.352\text{ mV}$ (bẫy thường gặp là nhầm với sai số cực đại $q/2 = 0.610\text{ mV}$). Bước 3: Bộ lọc số có $\alpha = \frac{T}{\tau + T} = \frac{0.01}{0.04 + 0.01} = 0.20$ (không phải $T/\tau = 0.25$); tính lần lượt $y[1] = 0 + 0.2(10 - 0) = 2.00$ và $y[2] = 2.0 + 0.2(10 - 2.0) = 3.60$. — **[Nguồn: Lecture 12 – Mục 12.5–12.6 / Slide 106–107, 123–125]**
- **Câu 101 (Dạng 11) — Đáp án: D** *(Độ khó: Dễ)* — Tốc độ ngõ ra giảm $n$ lần: $\omega_{out} = \frac{\omega}{n} = \frac{150}{10} = 15\text{ rad/s}$. Mô-men ngõ ra tăng $n$ lần có kể đến hiệu suất hộp giảm tốc $\eta_g$: $T_{out} = n\eta_g T = 10 \times 0.85 \times 0.5 = 4.25\text{ N}\cdot\text{m}$ — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 19]**
- **Câu 102 (Dạng 11) — Đáp án: B** *(Độ khó: Dễ)* — Góc bước ở chế độ bước đầy: $\theta_s = \frac{360^\circ}{\text{steps/rev}} = \frac{360^\circ}{200} = 1.8^\circ$. Tốc độ quay tính theo vòng/phút: $n = \frac{60 f_p \theta_s}{360^\circ} = \frac{60 \times 500 \times 1.8^\circ}{360^\circ} = 150\text{ rpm}$ — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 23]**
- **Câu 103 (Dạng 11) — Đáp án: D** *(Độ khó: Dễ)* — Từ quan hệ $\theta = 180^\circ \dfrac{t - 1\text{ ms}}{1\text{ ms}}$, suy ra độ rộng xung: $t = 1 + \frac{\theta}{180^\circ} = 1 + \frac{135^\circ}{180^\circ} = 1.75\text{ ms}$. Hệ số chu kỳ so với chu kỳ $T = 20\text{ ms}$: $D = \frac{t}{T} = \frac{1.75}{20} = 0.0875 = 8.75\%$ — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 27]**
- **Câu 104 (Dạng 11) — Đáp án: A** *(Độ khó: Dễ)* — Từ định nghĩa $\text{COP} = Q_c / P_{el}$, công suất hút nhiệt tại mặt lạnh là: $Q_c = \text{COP} \cdot P_{el} = 0.6 \times 50 = 30.0\text{ W}$. Theo bảo toàn năng lượng, công suất nhiệt cần tản tại mặt nóng là: $Q_h = Q_c + P_{el} = 30.0 + 50.0 = 80.0\text{ W}$ — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 40]**
- **Câu 105 (Dạng 11) — Đáp án: B** *(Độ khó: Dễ)* — Với bộ DAC dùng quy ước chia $2^N$ ($2^4 = 16$): $\text{LSB} = \frac{V_{ref}}{2^N} = \frac{4.80}{16} = 0.300\text{ V}$. Điện áp ngõ ra ứng với mã $D = 10$: $V_{out} = V_{ref}\frac{D}{2^N} = 4.80 \times \frac{10}{16} = 3.00\text{ V}$ — **[Nguồn: Lecture 13 – Mục 13.5 / Slide 72]**
- **Câu 106 (Dạng 11) — Đáp án: B** *(Độ khó: Trung bình)* — Quy đổi toàn bộ về đơn vị SI: $p = 150\text{ bar} = 150\times 10^5\text{ Pa} = 1.5\times 10^7\text{ Pa}$; $A = 20\text{ cm}^2 = 20\times 10^{-4}\text{ m}^2 = 2\times 10^{-3}\text{ m}^2$; $Q = 12\text{ L/min} = \frac{12\times 10^{-3}}{60} = 2\times 10^{-4}\text{ m}^3/\text{s}$. Tính lực đẩy, vận tốc và công suất: $F = pA = 1.5\times 10^7 \times 2\times 10^{-3} = 30000\text{ N} = 30\text{ kN}$; $v = \frac{Q}{A} = \frac{2\times 10^{-4}}{2\times 10^{-3}} = 0.1\text{ m/s}$; $P = pQ = 1.5\times 10^7 \times 2\times 10^{-4} = 3000\text{ W} = 3.0\text{ kW}$. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 36]**
- **Câu 107 (Dạng 11) — Đáp án: B** *(Độ khó: Trung bình)* — Hằng số thời gian của khâu lọc RC: $RC = (10\times 10^3) \times (0.1\times 10^{-6}) = 10^{-3}\text{ s} = 1.0\text{ ms}$. Điện áp trung bình, thời gian xác lập và độ gợn áp xấp xỉ: $V_{out} = D V_s = 0.5 \times 5 = 2.50\text{ V}$; $t_s \approx 4RC = 4.0\text{ ms}$; $\Delta V \approx \frac{D(1-D)V_s}{fRC} = \frac{0.5 \times 0.5 \times 5}{10^4 \times 10^{-3}} = 0.125\text{ V} = 125\text{ mV}$. — **[Nguồn: Lecture 13 – Mục 13.5 / Slide 75–76]**
- **Câu 108 (Dạng 11) — Đáp án: D** *(Độ khó: Trung bình)* — Bước 1: Lực nâng $F = mg = 50 \times 9.81 = 490.5\text{ N}$, công suất cơ hữu ích $P_{out} = Fv = 490.5 \times 0.4 = 196.20\text{ W}$. Bước 2: Công suất điện đầu vào phải chia cho hiệu suất: $P_{in} = P_{out}/\eta = 196.20 / 0.80 = 245.25\text{ W}$ (tránh lỗi nhân với $0.80$ hoặc bỏ qua hiệu suất). Bước 3: Áp dụng hệ số dự phòng $+40\%$ thu được $P_{\text{đm}} = 1.40 \times 245.25 = 343.35\text{ W}$. — **[Nguồn: Lecture 13 – Mục 13.1–13.2 / Slide 9, 11, 38–39]**
- **Câu 109 (Dạng 11) — Đáp án: D** *(Độ khó: Khó)* — Bước 1: Chế độ vi bước $1/8$ chia mỗi bước đủ thành $8$ vi bước nên tổng số vi bước mỗi vòng là $200 \times 8 = 1600$, suy ra góc vi bước $\theta_s = 360^\circ / 1600 = 0.225^\circ$. Bước 2: Số xung cần phát để quay góc $90^\circ$ là $N_p = \theta / \theta_s = 90^\circ / 0.225^\circ = 400\text{ xung}$. Bước 3: Tốc độ quay tính theo đơn vị rpm là $n = \frac{60 f_p \theta_s}{360^\circ} = \frac{60 \times 3200 \times 0.225}{360} = 120\text{ rpm}$ (quên nhân $60$ sẽ ra $2\text{ rps}$ thay vì rpm). — **[Nguồn: Lecture 13 – Mục 13.2–13.3 / Slide 21, 23–24, 50–52]**
- **Câu 110 (Dạng 11) — Đáp án: C** *(Độ khó: Khó)* — Bước 1: Với tầng BJT bão hòa, dòng cực B tối thiểu là $I_B = I_C / \beta_f = 1.0 / 50 = 0.020\text{ A} = 20\text{ mA}$, suy ra $R_{B,\max} = \frac{V_{pin} - V_{BE}}{I_B} = \frac{5.0 - 0.7}{0.020} = 215\,\Omega$ (quên trừ $V_{BE}$ sẽ ra $250\,\Omega$). Bước 2: Với DAC R-2R 3-bit, dùng đúng quy ước chia $2^N = 8$: mã `101` ứng với $D = 5$, nên $V_{out} = V_{ref}\left(\frac{b_2}{2} + \frac{b_1}{4} + \frac{b_0}{8}\right) = 8.0 \times \frac{5}{8} = 5.00\text{ V}$. Bẫy thường gặp là chia cho $2^3 - 1 = 7$ (quy tắc dành cho độ phân giải lệnh PWM) dẫn đến $5.71\text{ V}$, hoặc đọc ngược trọng số bit thành $3.00\text{ V}$. — **[Nguồn: Lecture 13 – Mục 13.4–13.5 / Slide 44, 61, 73–74]**
- **Câu 111 (Dạng 12) — Đáp án: D** *(Độ khó: Dễ)* — Với mạch Schmitt trigger đảo bão hòa đối xứng $\pm V_{sat}$, ta có $\Delta V = 2 V_{sat} k$: $k = \frac{\Delta V}{2V_{sat}} = \frac{4}{2 \times 12} = \frac{1}{6} \approx 0.167$. Từ $k = R_1/(R_1 + R_2)$, suy ra $R_2$: $R_2 = \frac{R_1}{k} - R_1 = 10 \times 6 - 10 = 50\text{ k}\Omega$ — **[Nguồn: Lecture 14 – Mục 14.3 / Slide 29]**
- **Câu 112 (Dạng 12) — Đáp án: A** *(Độ khó: Dễ)* — Bước 1: Điện áp ngưỡng chuyển mạch là $V_{th} = k_s r = 0.020 \times 75 = 1.50\text{ V}$ (nhầm độ nhạy $10\text{ mV}/^\circ\text{C}$ sẽ cho $0.75\text{ V}$). Bước 2: Tuổi thọ relay theo giây là $t_{life} = \frac{N_{\max}}{f_{sw}} = \frac{1.0 \times 10^5}{2} = 50000\text{ s}$. Bước 3: Đổi sang giờ bằng cách chia $3600$: $t_{life} = 50000 / 3600 \approx 13.89\text{ giờ}$ (chia $60$ sẽ nhầm sang phút thành $833.33$, còn chia sai $f_{sw}/2$ sẽ nhân đôi thành $27.78\text{ giờ}$). — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 12, 14]**
- **Câu 113 (Dạng 12) — Đáp án: B** *(Độ khó: Trung bình)* — Vì $1$ chu kỳ làm việc gồm $1$ lần đóng và $1$ lần ngắt ($2$ thao tác): $N = \frac{N_{op}}{2} = \frac{1.0\times 10^5}{2} = 5.0\times 10^4\text{ chu kỳ}$. Chu kỳ đóng/ngắt tối thiểu trong $1$ năm: $T_{min} = \frac{t_{year}}{N} = \frac{3.15\times 10^7}{5.0\times 10^4} = 630\text{ s}$. Từ $T = W(1/a + 1/b)$ với $1/a + 1/b = 1/0.2 + 1/0.05 = 25\text{ s}/^\circ\text{C}$: $W = \frac{T_{min}}{1/a + 1/b} = \frac{630}{25} = 25.2^\circ\text{C}$ — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 18]**
- **Câu 114 (Dạng 12) — Đáp án: A** *(Độ khó: Trung bình)* — Độ vọt lố xấp xỉ do thời gian trễ $t_d$ tại ngưỡng trên $y_H$: $\Delta T = \frac{T_\infty - y_H}{\tau}\,t_d = \frac{145 - 105}{200} \times 10 = 2.0^\circ\text{C}$. Biên độ dao động đỉnh–đỉnh thực tế kể cả vọt lố hai phía: $W_{pp} = W + 2\Delta T = 10 + 2 \times 2.0 = 14.0^\circ\text{C}$ — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 42]**
- **Câu 115 (Dạng 12) — Đáp án: B** *(Độ khó: Trung bình)* — Với mạch Schmitt trigger đảo đơn cực ($0$ đến $V_{out}$), không có hệ số $2$: $k = \frac{R_1}{R_1 + R_2} = \frac{V_H - V_L}{V_{out}} = \frac{3.0 - 2.0}{5.0} = 0.2$. Suy ra $R_2$ và $V_{ref}$: $R_2 = \frac{R_1}{k} - R_1 = \frac{10}{0.2} - 10 = 40\text{ k}\Omega$; $V_{ref} = V_L\frac{R_1 + R_2}{R_2} = 2.0 \times \frac{10 + 40}{40} = 2.50\text{ V}$. — **[Nguồn: Lecture 14 – Mục 14.3 / Slide 33]**
- **Câu 116 (Dạng 12) — Đáp án: C** *(Độ khó: Trung bình)* — Bước 1: Khởi đầu $u = 0$; lần lượt duyệt từng mẫu với quy tắc $y > 5 \Rightarrow u = 1$, $y < 3 \Rightarrow u = 0$, $3 \le y \le 5 \Rightarrow$ giữ trạng thái cũ. Bước 2: Mẫu $4.2$ trong dải $\to 0$; mẫu $5.3 > 5 \to 1$; mẫu $4.5$ trong dải $\to 1$; mẫu $3.2$ trong dải $\to 1$; mẫu $2.8 < 3 \to 0$; mẫu $4.0$ trong dải $\to 0$; mẫu $5.1 > 5 \to 1$. Bước 3: Thu được chuỗi `0, 1, 1, 1, 0, 0, 1`. Các chuỗi sai do bỏ qua vùng trễ quanh $4^\circ\text{C}$, tự đặt về $0$ trong vùng chết hoặc đảo ngược chiều tác động. — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 22, 62]**
- **Câu 117 (Dạng 12) — Đáp án: A** *(Độ khó: Trung bình)* — Bước 1: Bề rộng vùng trễ là $W = 1.6 - 1.2 = 0.4\text{ m}$. Bước 2: Khi bơm chạy, lưu lượng vào ròng là $Q_{in} - Q_{out} = 0.008\text{ m}^3/\text{s}$, nên tốc độ dâng thực tế là $v_{up} = \frac{Q_{in} - Q_{out}}{A} = \frac{0.008}{0.5} = 0.016\text{ m/s}$; khi bơm tắt, nước hạ với $v_{down} = \frac{Q_{out}}{A} = \frac{0.002}{0.5} = 0.004\text{ m/s}$. Bước 3: Thời gian bơm chạy $t_{on} = W/v_{up} = 0.4/0.016 = 25.0\text{ s}$, thời gian bơm nghỉ $t_{off} = W/v_{down} = 0.4/0.004 = 100.0\text{ s}$ và chu kỳ $T = t_{on} + t_{off} = 125.0\text{ s}$. Lỗi phổ biến là quên trừ $Q_{out}$ khi bơm đang chạy ($t_{on} = 20.0\text{ s}$), cộng nhầm $Q_{out}$ ($t_{on} = 16.7\text{ s}$) hoặc hoán đổi $t_{on}$ với $t_{off}$. — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 17, 23, 63]**
- **Câu 118 (Dạng 12) — Đáp án: B** *(Độ khó: Khó)* — Áp dụng công thức hai ngưỡng chuyển mạch của mạch Schmitt trigger đảo có $V_{ref}$: $V_H = \frac{V_{ref}R_2 + V_{sat}R_1}{R_1 + R_2} = \frac{3 \times 50 + 12 \times 10}{10 + 50} = \frac{270}{60} = 4.50\text{ V}$; $V_L = \frac{V_{ref}R_2 - V_{sat}R_1}{R_1 + R_2} = \frac{3 \times 50 - 12 \times 10}{10 + 50} = \frac{30}{60} = 0.50\text{ V}$. — **[Nguồn: Lecture 14 – Mục 14.3 / Slide 32]**
- **Câu 119 (Dạng 12) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Xác định các thông số nhiệt bậc 1: $K = R_{th} P = 2.0 \times 60 = 120^\circ\text{C}$, $\tau = R_{th} C = 2.0 \times 100 = 200\text{ s}$, và nhiệt độ xác lập $T_\infty = T_a + K = 25 + 120 = 145^\circ\text{C}$. Bước 2: Thời gian làm nóng từ $25^\circ\text{C}$ lên $105^\circ\text{C}$ là $t_{\text{warm}} = \tau \ln\frac{T_\infty - T_0}{T_\infty - T_1} = 200 \ln\frac{145 - 25}{145 - 105} = 200 \ln 3 \approx 219.72\text{ s}$. Các kết quả nhiễu do quên cộng $T_a$ vào $T_\infty$ ($369.17\text{ s}$), dùng nhầm $\log_{10}$ thay vì $\ln$ ($95.42\text{ s}$) hoặc xấp xỉ tuyến tính theo độ dốc ban đầu ($133.33\text{ s}$). — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 36–38]**
- **Câu 120 (Dạng 12) — Đáp án: A** *(Độ khó: Khó)* — Bước 1: Ngưỡng so sánh nằm giữa hai mức trắng và đen: $V_{th} = \frac{V_{\text{white}} + V_{\text{black}}}{2} = \frac{3.8 + 0.6}{2} = 2.20\text{ V}$ (bẫy là lấy hiệu chia đôi ra $1.60\text{ V}$). Bước 2: Điện trở hạn dòng LED phát là $R_{LED} = \frac{V_{cc} - V_F}{I_F} = \frac{5.0 - 1.4}{0.020} = 180\,\Omega$ (quên trừ $V_F$ ra $250\,\Omega$). Bước 3: Với PNP có cực E nối $V_{cc}$, dòng cực B là $I_B = I_C / \beta = 200 / 50 = 4\text{ mA}$, suy ra $R_B = \frac{V_{cc} - V_{EB} - V_{OP}}{I_B} = \frac{5.0 - 0.7 - 0.3}{0.004} = 1000\,\Omega$ (quên trừ $V_{OP}$ sẽ cho $1075\,\Omega$). — **[Nguồn: Lecture 14 – Mục 14.5 / Slide 53–54, 58]**
